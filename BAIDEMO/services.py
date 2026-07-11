from sqlalchemy.orm import Session
from moduls import GroupModel
from fastapi import Request, status, HTTPException
from response import create_response

def get_team_services(request: Request, db: Session):
    list_team = db.query(GroupModel).all()
    if not list_team:
        raise HTTPException(
            status_code= status.HTTP_400_BAD_REQUEST,
            detail= "Hiện tại chưa có danh sách nào"
        )
    list_data = [
        {
            "country_name" : item.country_name,
            "coach_name" : item.coach_name,
            "group_name" : item.group_name,
            "point" : item.point
        }
        for item in list_team
    ]
    return create_response(request, status.HTTP_200_OK, "Danh sách dội bóng:", list_data)

def get_team_id_services(id, request: Request, db: Session):
    team = db.query(GroupModel).filter(GroupModel.id == id).first()
    if not team:
        raise HTTPException (status_code= status.HTTP_404_NOT_FOUND, detail= "Không tìm thấy đội")
    team_data = {
        "id" : team.id,
        "country_name" : team.country_name,
        "coach_name" : team.coach_name,
        "group_name" : team.group_name,
        "point" : team.point
    }

    return create_response(request, status.HTTP_200_OK, "Đội bạn cần tìm là: ", team_data)
def create_group_services(request: Request , db: Session, data):
    check_group = db.query(GroupModel).filter(GroupModel.country_name == data.country_name).first()
    if check_group:
        raise HTTPException(
            status_code = status.HTTP_400_BAD_REQUEST,
            detail = "Quốc gia này đã tồn tại đôi tuyển"
        )
    try:
        new_group = GroupModel(**data.model_dump())
        db.add(new_group)
        db.commit()
        db.refresh(new_group)

        return create_response(request, status.HTTP_201_CREATED, "Thêm đội thành công", new_group)
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code= status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail= f"LỖI: {e}"
        )
    
def update_team_service( data, id: int,request: Request, db: Session):
    update_data = db.query(GroupModel).filter(GroupModel.id == id).first()
    if not update_data:
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND,
            detail= "Hệ thống không có đội này"
        )
    
    try:
        update = data.model_dump(exclude_unset = True)
        for key, value in update.items():
            setattr(update_data, key, value)

        data_in = {
            "country_name" : update_data.country_name,
            "coach_name" : update_data.coach_name,
            "group_name" : update_data.group_name,
            "point" : update_data.point
        }
        db.commit()
        db.refresh(update_data)
        
        return create_response(request, status.HTTP_200_OK, "Cập nhật thành công", data_in)
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code= status.HTTP_500_INTERNAL_SERVER_ERROR, detail= f"Lỗi {e}")
    
def delete_team_id_services(id, request: Request, db: Session):
    team = db.query(GroupModel).filter(GroupModel.id == id).first()
    if not team:
        raise HTTPException (status_code= status.HTTP_404_NOT_FOUND, detail= "Không tìm thấy đội")
    try:
        team_data = {
            "id" : team.id,
            "country_name" : team.country_name,
            "coach_name" : team.coach_name,
            "group_name" : team.group_name,
            "point" : team.point
        }

        db.delete(team)
        db.commit()
        

        return create_response(request, status.HTTP_200_OK, "Xóa thành công", team_data)
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code= status.HTTP_500_INTERNAL_SERVER_ERROR, detail= f"Lỗi: {e}")
    
def search_team_services(group_name, request: Request, db: Session):
    list_find = db.query(GroupModel).filter(GroupModel.group_name.contains(group_name)).all()
    if not list_find:
        raise HTTPException(
            status_code= status.HTTP_404_NOT_FOUND,
            detail= "Không tìm thấy đội nào"
        )
    
    list_data = [
        {
            "country_name" : item.country_name,
            "coach_name" : item.coach_name,
            "group_name" : item.group_name,
            "point" : item.point
        }
        for item in list_find
    ]
    return create_response(request, status.HTTP_200_OK, "Danh sách dội bóng:", list_data)

def sort_team_services_lower(require, request: Request, db: Session):
    if require == "desc":
        list_sort = db.query(GroupModel).order_by(GroupModel.point.desc()).all()
    elif require == "asc":
        list_sort = db.query(GroupModel).order_by(GroupModel.point.asc()).all()

    list_data = [
        {
            "country_name" : item.country_name,
            "coach_name" : item.coach_name,
            "group_name" : item.group_name,
            "point" : item.point
        }
        for item in list_sort
    ]
    return create_response(request, status.HTTP_200_OK, "Danh sách dội bóng:", list_data)


