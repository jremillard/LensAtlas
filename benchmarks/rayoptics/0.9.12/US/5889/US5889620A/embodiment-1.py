"""Zoom viewfinder, angular magnification 0.47 to 1.17. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4
    1: (12.30517, 1.07581),
    2: (6.39377, 4.81279),
    3: (2.6549, 10.72175),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-8.4242, 3.0602e-05, 8.033e-06, -6.1918e-07, 1.7469e-08, 0.0, 0.0, 0.0),
    3: (-3.3034, 4.6366e-05, -2.2893e-06, -5.3163e-07, -3.6147e-09, -2.8136e-10, 8.4243e-11, -7.0649e-13),
    4: (-0.762, 0.00011224, -6.3043e-06, -1.6303e-07, -4.6213e-09, 0.0, 0.0, 0.0),
    7: (-3.5, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (-4.3287, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d4):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-15.1834, 1.0, 1.58518),  # 1
        (14.6781, d2, None),
        (9.318, 3.0, 1.49108),
        (-9.6218, d4, None),
        (440.1634, 1.0, 1.58518),  # 5
        (13.3755, 15.8, None),
        (13.7046, 3.0, 1.49108),
        (-21.7772, 7.2869, None),
        (0.0, 1.0, 1.52216),
        (0.0, 8.39, None),  # 10
        (0.0, 15.24, 1.5711),
        (0.0, 1.0, None),
        (20.3196, 3.0, 1.49108),
        (-20.3618, 15.0, None),
        (0.0, 0.0, None),  # 15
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


def angular_magnification(opm):
    """Paraxial, for the ray through the middle of the stop, the pupil of the eye."""
    ray = opm["analysis_results"]["parax_data"].pr_ray
    return abs(float(ray[-2][1]) / float(ray[0][1]))


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["gamma_1"] = angular_magnification(lens)
out["dioptre"] = 1000 / focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["gamma_2"] = angular_magnification(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["gamma_3"] = angular_magnification(lens)
print(json.dumps(out))
