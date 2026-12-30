"""Lithography lens for 248 nm, NA 0.8, table 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.2  # nm
STOP = 36
EPD = 1.0  # no value depends on it
DISTANCE = 32.75  # of the object
OBJECT_INDEX = 0.999982

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 9.53339646e-08, -3.34404782e-12, 1.96004118e-16, 8.21742864e-21, -5.28631864e-24, 4.96925973e-28),
    5: (0.0, 2.89631842e-08, 7.7423759e-13, -2.72916513e-16, -8.20523716e-21, 4.42916563e-24, -5.10235191e-28),
    20: (0.0, 1.99502967e-08, -7.64732709e-13, 3.50640997e-18, -2.76255251e-22, -3.64439666e-26, 5.10177997e-31),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (480.223886444, 16.335451604, 1.50839641),  # 1
    (-1314.056977504, 2.406701682, 0.999982),
    (329.047567482, 20.084334424, 1.50839641),
    (-305.091682732, 4.977873027, 0.999982),
    (383.800850809, 34.498893572, 1.50839641),  # 5
    (132.468446407, 27.572735356, 0.999982),
    (-146.238861297, 7.0, 1.50839641),
    (202.067070373, 26.902804948, 0.999982),
    (-124.60415239, 7.0, 1.50839641),
    (-9484.579900199, 32.328722869, 0.999982),  # 10
    (-199.920035154, 13.239699068, 1.50839641),
    (-156.061108055, 0.750000376, 0.999982),
    (-647.599685325, 32.765465982, 1.50839641),
    (-169.327287667, 0.75, 0.999982),
    (54987.154632328, 43.791248851, 1.50839641),  # 15
    (-198.179168899, 0.75, 0.999982),
    (179.965671297, 37.961498762, 1.50839641),
    (730.008903751, 0.75, 0.999982),
    (155.80215006, 40.190627192, 1.50839641),
    (525.570694901, 3.398727679, 0.999982),  # 20
    (210.625893853, 10.671567855, 1.50839641),
    (118.365024068, 39.388505884, 0.999982),
    (-290.993996128, 7.0, 1.50839641),
    (153.643732808, 24.440280468, 0.999982),
    (-364.763623225, 7.0, 1.50839641),  # 25
    (201.419421908, 40.566258495, 0.999982),
    (-109.336657265, 7.0, 1.50839641),
    (1061.293067334, 13.765515688, 0.999982),
    (-569.739152405, 43.187833722, 1.50839641),
    (-187.461049756, 0.75, 0.999982),  # 30
    (1880.153525684, 40.009394091, 1.50839641),
    (-286.975850149, 0.75, 0.999982),
    (1960.53535423, 35.788625356, 1.50839641),
    (-378.322213808, 11.7059, 0.999982),
    (0.0, -4.1059, 0.999982),  # 35
    (665.988216308, 27.299895961, 1.50839641),
    (-1514.956732781, 0.75, 0.999982),
    (392.166724592, 35.529695156, 1.50839641),
    (-2215.367253951, 37.377386813, 0.999982),
    (-235.632993037, 38.989537996, 1.50839641),  # 40
    (-252.020337993, 0.835229633, 0.999982),
    (269.631401556, 32.688617719, 1.50839641),
    (1450.501345093, 0.750000001, 0.999982),
    (138.077824305, 29.652384517, 1.50839641),
    (255.416969175, 2.589243681, 0.999982),  # 45
    (139.090220366, 30.752909421, 1.50839641),
    (560.532964454, 8.142484947, 0.999982),
    (0.0, 73.619847203, 1.50839641),
    (0.0, 0.9, 0.999982),
    (0.0, 4.0, 1.50839641),  # 50
    (0.0, 12.0, 0.999982),  # 51
]


def build(table, distance=1e10, front=1.0):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    sm.gaps[0].medium = ConstantIndex(front, "front")
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE, front=OBJECT_INDEX)
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
print(json.dumps(out))
