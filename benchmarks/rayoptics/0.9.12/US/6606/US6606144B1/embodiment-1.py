"""Lithography lens for 157 nm, 1:4, NA 0.75, with six aspheres. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 25
EPD = 1.0  # no value depends on it
DISTANCE = 40.6446  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 1.9314e-07, -8.24604e-12, 2.9028e-16, -1.63368e-20, -7.4815e-24, 1.91873e-27),
    4: (0.0, 4.89084e-08, -2.20485e-12, 9.62305e-17, -2.87934e-21, 3.18426e-26, 7.36564e-31),
    11: (0.0, -3.50067e-09, -2.54455e-13, -4.64126e-18, -3.07104e-22, -2.47414e-28, -4.75856e-31),
    18: (0.0, 1.03662e-07, -1.41741e-11, 4.95429e-16, 5.67158e-20, -6.55441e-24, 2.27245e-28),
    27: (0.0, 1.66512e-08, 5.72516e-14, -9.31419e-18, -1.4199e-22, 3.47373e-27, -3.57575e-32),
    37: (0.0, -8.273e-09, -1.50446e-11, -1.19559e-15, -3.67677e-20, 1.4036e-23, 4.43761e-27),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-446.6132, 12.0, 1.5593067),  # 1
    (554.7232, 22.58, None),
    (-92.3259, 46.8618, 1.5593067),
    (-6695.3973, 1.1105, None),
    (3832.993, 50.0, 1.5593067),  # 5
    (-179.0867, 2.1599, None),
    (552.3099, 44.4615, 1.5593067),
    (-337.8904, 72.313, None),
    (416.2197, 34.5857, 1.5593067),
    (-885.0528, 1.0, None),  # 10
    (179.8393, 45.7388, 1.5593067),
    (-3356.1983, 59.3145, None),
    (-4096.8404, 12.0, 1.5593067),
    (160.6568, 14.5833, None),
    (-317.8664, 12.0, 1.5593067),  # 15
    (146.7839, 35.8889, None),
    (-96.9946, 12.8163, 1.5593067),
    (190.5253, 13.5021, None),
    (-335.6495, 50.0, 1.5593067),
    (-220.3094, 1.0, None),  # 20
    (-2196.6594, 26.1615, 1.5593067),
    (-200.6039, 62.7317, None),
    (245.0, 38.2977, 1.5593067),
    (-522.029, 1.0, None),
    (0.0, 17.3237, None),  # 25
    (-268.672, 20.2571, 1.5593067),
    (312.7719, 6.2767, None),
    (421.1502, 30.5995, 1.5593067),
    (-570.5232, 1.0, None),
    (392.6194, 38.7693, 1.5593067),  # 30
    (-392.6194, 18.3534, None),
    (208.4943, 34.419, 1.5593067),
    (993.1946, 13.7466, None),
    (100.178, 50.0, 1.5593067),
    (182.3029, 1.4636, None),  # 35
    (100.1446, 20.5148, 1.5593067),
    (166.7499, 6.9737, None),
    (23871.5667, 36.7374, 1.5593067),
    (0.0, 10.8134, None),  # 39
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["image"] = focus(lens)
print(json.dumps(out))
