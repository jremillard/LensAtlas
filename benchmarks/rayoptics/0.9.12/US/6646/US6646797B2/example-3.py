"""Catadioptric lithography lens for 193.4 nm, 4 times smaller, NA 0.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.4  # nm
STOP = 39
EPD = 1.0  # no value depends on it
DISTANCE = 94.836386  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (0.0, -2.68228e-09, 9.58987e-15, -5.86009e-20, -1.17463e-24),
    20: (0.0, -2.68228e-09, 9.58987e-15, -5.86009e-20, -1.17463e-24),
    40: (-0.806915, -1.82595e-09, -3.30691e-14, -6.82492e-19, -1.50418e-23),
    43: (0.0, 4.80787e-09, -9.34126e-14, 7.11029e-19, 1.85034e-23),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (650.97957, 27.0, 1.501265),  # 1
    (-347.82508, 1.0, None),
    (215.02562, 25.0, 1.501265),
    (267.11861, 16.241393, None),
    (-1191.93512, 20.0, 1.501265),  # 5
    (376.62657, 16.421979, None),
    (2423.98207, 19.469031, 1.501265),
    (481.45386, 340.747306, None),
    (543.50711, 45.0, 1.501265),
    (-4414.45734, 293.563955, None),  # 10
    (555.10097, 20.0, 1.501265),
    (320.88231, 7.0, None),
    (366.76657, 47.0, 1.441817),
    (-566.1383, 6.046749, None),
    (-414.83076, 20.0, 1.501265),  # 15
    (2344.01933, 100.862326, None),
    (-242.79738, 25.0, 1.501265),
    (-8238.60039, 25.961796, None),
    (-397.44578, -25.961796, "mirror"),
    (-8238.60039, -25.0, 1.501265),  # 20
    (-242.79738, -100.862326, None),
    (2344.01933, -20.0, 1.501265),
    (-414.83076, -6.046749, None),
    (-566.1383, -47.0, 1.441817),
    (366.76657, -7.0, None),  # 25
    (320.88231, -20.0, 1.501265),
    (555.10097, -293.563955, None),
    (-4414.45734, -45.0, 1.501265),
    (543.50711, -288.623356, None),
    (0.0, 210.68423, "mirror"),  # 30
    (764.66537, 24.0, 1.501265),
    (-1086.13236, 344.326892, None),
    (752.5734, 28.0, 1.501265),
    (-847.8525, 12.261977, None),
    (-411.95512, 22.0, 1.501265),  # 35
    (-911.01214, 292.015674, None),
    (536.03324, 30.0, 1.501265),
    (2371.38066, 193.69893, None),
    (0.0, 70.0, None),
    (257.70928, 40.426938, 1.501265),  # 40
    (695.08658, 0.2, None),
    (260.6372, 48.0, 1.501265),
    (-2292.01101, 16.503311, None),
    (-1115.57682, 25.0, 1.441817),
    (3092.66092, 15.075726, None),  # 45
    (234.20418, 52.919955, 1.501265),
    (1020.54167, 19.298313, None),
    (161.80016, 47.293104, 1.501265),
    (98.9793, 7.175193, None),
    (125.35073, 65.602116, 1.501265),  # 50
    (-965.45665, 1.0, None),
    (0.0, 6.0, 1.501265),
    (0.0, 16.0, None),  # 53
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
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
out["bf"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
