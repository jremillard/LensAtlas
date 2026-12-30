"""Lithography lens for 248 nm, NA 0.8, working example 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.4  # nm
STOP = 42
EPD = 1.0  # no value depends on it
DISTANCE = 56.937  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, -3.81013e-09, 2.15522e-13, 7.31492e-18, -1.31012e-21, 0.0, 0.0),
    33: (1.223505, -1.41105e-08, 3.15056e-12, 5.33738e-17, 6.14925e-22, -3.11253e-25, 1.59082e-29),
    37: (-0.445417, -2.99871e-09, -3.87784e-13, 4.85381e-18, -1.27131e-21, 1.09975e-25, -4.70926e-30),
    54: (0.0, 6.70585e-09, 9.66412e-13, -5.16458e-17, 1.16221e-21, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-255.794, 13.0, 1.50839),  # 1
    (304.711, 8.549, None),
    (1523.076, 26.352, 1.50839),
    (-290.961, 1.0, None),
    (707.183, 24.451, 1.50839),  # 5
    (-337.153, 1.0, None),
    (342.978, 29.211, 1.50839),
    (-406.487, 1.0, None),
    (262.194, 17.0, 1.50839),
    (192.603, 6.83, None),  # 10
    (282.569, 31.441, 1.50839),
    (-296.721, 1.0, None),
    (-2000.0, 12.774, 1.50839),
    (156.41, 25.862, None),
    (-217.396, 12.0, 1.50839),  # 15
    (193.187, 23.071, None),
    (-229.962, 12.5, 1.50839),
    (753.548, 29.591, None),
    (-125.018, 18.0, 1.50839),
    (-470.631, 6.215, None),  # 20
    (-322.848, 29.532, 1.50839),
    (-168.545, 1.0, None),
    (0.0, 40.488, 1.50839),
    (-267.922, 1.0, None),
    (2058.177, 44.221, 1.50839),  # 25
    (-319.862, 1.0, None),
    (308.013, 47.495, 1.50839),
    (-1379.214, 1.0, None),
    (171.065, 46.313, 1.50839),
    (475.356, 20.101, None),  # 30
    (465.085, 20.822, 1.50839),
    (118.145, 46.805, None),
    (-210.732, 12.0, 1.50839),
    (186.081, 44.774, None),
    (-120.565, 12.85, 1.50839),  # 35
    (0.0, 11.978, None),
    (-477.987, 39.928, 1.50839),
    (-169.679, 4.102, None),
    (0.0, 8.911, None),
    (682.568, 40.816, 1.50839),  # 40
    (-391.897, 0.0, None),
    (0.0, 9.07, None),
    (1500.0, 49.868, 1.50839),
    (-274.701, 12.416, None),
    (-214.373, 27.25, 1.50839),  # 45
    (-282.422, 10.0, None),
    (260.913, 40.405, 1.50839),
    (1226.772, 1.0, None),
    (188.0, 39.907, 1.50839),
    (444.503, 1.0, None),  # 50
    (178.0, 29.185, 1.50839),
    (308.504, 1.0, None),
    (149.159, 33.191, 1.50839),
    (474.418, 3.897, None),
    (612.596, 24.177, 1.50839),  # 55
    (65.478, 6.451, None),
    (66.0, 60.0, 1.50839),
    (368.643, 8.556, None),  # 58
]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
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
lens = build(ROWS, distance=DISTANCE)
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
print(json.dumps(out))
