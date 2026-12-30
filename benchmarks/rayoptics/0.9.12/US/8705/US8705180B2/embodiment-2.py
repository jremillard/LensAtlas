"""Zoom lens, 11 elements, 16.146 to 53.851 mm, f/3.6 to 5.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.81  # no value depends on it

POSITIONS = {  # d3, d9, d11, d17, d21, d25
    1: (0.44012, 3.7407, 18.45697, 5.92655, 28.29985, 0.499966),
    2: (8.55784, 3.93725, 8.08099, 3.05743, 41.24833, 0.499935),
    3: (22.14102, 4.34529, 2.59987, 1.65001, 54.53266, 0.499901),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -6.13912e-05, 6.02764e-07, -3.68927e-09, -5.86282e-12),
    7: (0.0, -9.55771e-05, 6.67024e-07, -5.78157e-09, 3.44512e-12),
    13: (0.0, -2.21195e-05, -1.07672e-06, 1.98544e-08, -3.47093e-10),
    14: (0.0, 5.12674e-06, -9.9431e-07, 1.53589e-08, -2.789e-10),
    18: (-1.2879, -1.57778e-05, -7.80973e-08, -8.69905e-10, 3.89552e-12),
    19: (0.98584, 4.43195e-05, 5.66872e-08, -2.64609e-09, 1.33387e-11),
}  # fmt: skip


def rows(d3, d9, d11, d17, d21, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (43.11718, 1.29999, 1.84666),  # 1
        (31.73933, 5.57706, 1.6968),
        (190.09719, d3, None),
        (55.24695, 0.97008, 2.001),
        (10.53158, 7.00758, None),  # 5
        (-37.69153, 0.8, 1.6935),
        (39.79764, 0.12, None),
        (35.75261, 4.22772, 1.84666),
        (-27.02142, d9, None),
        (-22.16816, 0.8, 1.603),  # 10
        (-68.86241, d11, None),
        (0.0, 1.4502, None),
        (17.70983, 4.9951, 1.51633),
        (-25.76032, 0.1, None),
        (24.82196, 3.73181, 1.53172),  # 15
        (-18.83887, 1.44999, 1.834),
        (19.93203, d17, None),
        (18.95445, 5.3, 1.58913),
        (-22.79198, 0.1, None),
        (46.1065, 0.8, 1.90366),  # 20
        (16.80062, d21, None),
        (0.0, 0.7, 1.5377),
        (0.0, 1.5, None),
        (0.0, 0.7, 1.5),
        (0.0, d25, None),  # 25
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


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
