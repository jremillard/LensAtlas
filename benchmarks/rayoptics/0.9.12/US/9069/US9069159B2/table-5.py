"""Zoom lens, 7 elements, 5.15 to 14.56 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.26  # no value depends on it

POSITIONS = {  # d6, d13, d15
    1: (9.0846, 3.8525, 2.6803),
    2: (4.6601, 7.0199, 2.4023),
    3: (0.7, 13.4774, 2.6767),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    5: (-0.067727194, 0.000893028, -9.6964e-05, 2.86381e-05, -4.29759e-06, 3.53802e-07, -1.42766e-08, 2.18704e-10),
    8: (-0.001581346, -0.001142905, 0.000175638, -9.60038e-05, 2.55674e-05, -3.99166e-06, 2.75482e-07, 1.78878e-09),
    9: (0.0, -3.46092e-05, -7.11964e-05, 0.000121875, -6.04308e-05, 1.28349e-05, -9.77908e-07, 0.0),
    13: (0.0, 0.002307479, 0.000377905, -0.000154326, 3.19407e-05, -7.48753e-07, -1.78854e-07, 0.0),
    15: (0.0, 0.000408082, -5.35629e-05, 3.27124e-06, -3.99887e-08, -4.38902e-09, 1.40744e-10, 0.0),
}  # fmt: skip


def rows(d6, d13, d15):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (80.3517, 0.6, 1.89),  # 1
        (5.1152, 1.8, None),
        (15.4596, 1.65, 1.74),
        (-15.5858, 0.1, None),
        (-12.5861, 0.6, 1.59),  # 5
        (-280.5606, d6, None),
        (0.0, 0.1, None),
        (5.3119, 1.59, 1.59),
        (-72.9007, 0.1, None),
        (8.5454, 1.682, 1.89),  # 10
        (-15.3733, 0.1, None),
        (-43.8698, 0.991, 1.83),
        (3.8474, d13, None),
        (60.0, 1.6, 1.59),
        (-12.8951, d15, None),  # 15
        (0.0, 0.72, 1.51633),
        (0.0, 0.59, None),  # 17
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
