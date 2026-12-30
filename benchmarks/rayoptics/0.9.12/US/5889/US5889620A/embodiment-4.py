"""Zoom viewfinder, angular magnification 0.46 to 0.81. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6
    1: (6.87908, 1.13449, 12.67853),
    2: (4.22846, 2.4307, 14.03294),
    3: (2.08685, 5.64693, 12.95832),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-13.3843, 2.7732e-05, 1.7889e-05, -2.9991e-06, 1.8759e-07, 0.0, 0.0, 0.0),
    3: (-6.8798, 0.00023514, 0.00018689, -5.6446e-05, 7.2011e-06, -4.0422e-07, -1.9716e-09, 8.2776e-10),
    4: (2.81, 0.0009827, 0.00015457, -1.6221e-05, 1.105e-06, 0.0, 0.0, 0.0),
    7: (-3.5, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (-4.3287, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-10.2693, 1.0, 1.58518),  # 1
        (17.7496, d2, None),
        (7.9334, 3.465, 1.49108),
        (-7.2651, d4, None),
        (17.6678, 1.0, 1.58518),  # 5
        (9.2991, d6, None),
        (10.4096, 3.0, 1.49108),
        (-21.486, 1.1359, None),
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
