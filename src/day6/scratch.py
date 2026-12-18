import numpy as np

if __name__ == "__main__":
    ID_1 = np.array([47, 30])
    ID_2 = np.array([29, 59])
    ID_3 = np.array([56, 35])

    print(np.linalg.norm(np.abs(ID_1 - ID_3)))
    print(np.linalg.norm(np.abs(ID_1 - ID_2)))
    print(np.linalg.norm(np.abs(ID_3 - ID_2)))

    print(
        np.linalg.norm(np.abs(ID_2 - ID_3)) ** 2,
        np.linalg.norm(np.abs(ID_1 - ID_2)) ** 2
        + np.linalg.norm(np.abs(ID_1 - ID_3) ** 2),
    )
