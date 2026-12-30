"""Lithography lens for 157 nm, NA 0.8, table 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 157.6  # nm
STOP = 40
EPD = 1.0  # no value depends on it
DISTANCE = 32.0  # of the object
OBJECT_INDEX = 1.0000032

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    7: (-0.8141, -1.9329025e-07, 4.1665932e-11, -4.7788525e-15, 3.2860579e-19, -1.0353791e-22, 2.3974301e-26),
    8: (-1.0887, 1.5741476e-08, 1.630995e-11, -4.8504855e-15, 9.4850106e-19, -2.3791831e-22, 3.606927e-26),
    13: (4235.0115, 1.1616012e-07, -1.3736028e-11, -1.7518171e-16, 1.5691775e-19, -1.5713527e-23, 5.8961427e-28),
    23: (0.0, 1.3578256e-09, -2.3150666e-13, 2.1483112e-17, -7.8449533e-22, -4.2373268e-26, 1.1736643e-31),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 3.3863, 1.0000032),  # 1
    (331.16335, 17.9639, 1.55840983),
    (-319.61606, 1.4764, 1.0000032),
    (766.33739, 17.1626, 1.55840983),
    (-447.35707, 0.75, 1.0000032),  # 5
    (308.08075, 26.1678, 1.55840983),
    (-256.92156, 0.7819, 1.0000032),
    (-199.45907, 7.0, 1.55840983),
    (115.4599, 26.0557, 1.0000032),
    (-155.55594, 7.0, 1.55840983),  # 10
    (181.53867, 32.6854, 1.0000032),
    (-105.04755, 7.6231, 1.55840983),
    (-6182.62669, 16.7673, 1.0000032),
    (-441.26345, 27.098, 1.55840983),
    (-151.99078, 2.3182, 1.0000032),  # 15
    (-613.72525, 45.3724, 1.55840983),
    (-150.62373, 2.56, 1.0000032),
    (1648.39133, 42.5384, 1.55840983),
    (-255.1668, 2.8526, 1.0000032),
    (154.43258, 47.9152, 1.55840983),  # 20
    (1162.40083, 0.9293, 1.0000032),
    (261.10068, 20.3836, 1.55840983),
    (614.72638, 0.8679, 1.0000032),
    (359.5755, 7.1688, 1.55840983),
    (126.93057, 40.7549, 1.0000032),  # 25
    (-253.19076, 7.0, 1.46483148),
    (132.03893, 28.1803, 1.0000032),
    (-338.99007, 7.6119, 1.46483148),
    (222.37424, 39.2027, 1.0000032),
    (-109.89694, 7.0957, 1.46483148),  # 30
    (705.10739, 19.4289, 1.0000032),
    (-706.15848, 29.6771, 1.47810153),
    (-180.71599, 5.7404, 1.0000032),
    (1725.4756, 35.9041, 1.47810153),
    (-263.01716, 0.75, 1.0000032),  # 35
    (619.82793, 64.0446, 1.47810153),
    (-197.02647, 0.7501, 1.0000032),
    (-195.86177, 7.0, 1.46483148),
    (-469.6201, 0.75, 1.0000032),
    (0.0, 0.7506, 1.0000032),  # 40
    (640.89331, 25.4585, 1.47810153),
    (-1089.9379, 0.9804, 1.0000032),
    (322.10814, 34.1022, 1.47810153),
    (-1728.50099, 31.9282, 1.0000032),
    (-234.49414, 46.2734, 1.55840983),  # 45
    (-251.23696, 0.9747, 1.0000032),
    (171.21141, 29.5028, 1.47810153),
    (452.30145, 0.8871, 1.0000032),
    (126.18074, 28.8314, 1.47810153),
    (223.89401, 0.7968, 1.0000032),  # 50
    (132.33315, 25.8193, 1.47810153),
    (477.74508, 6.4573, 1.0000032),
    (0.0, 59.6825, 1.55840983),
    (0.0, 0.8386, 1.0000032),
    (0.0, 4.0, 1.55840983),  # 55
    (0.0, 12.00081, 1.0000032),  # 56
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
