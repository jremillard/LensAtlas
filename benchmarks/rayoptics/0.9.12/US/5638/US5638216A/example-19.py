"""Zoom lens, 9 elements, 1 to 9.5 mm, f/1.8 to 2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d14, d17, d19
    1: (0.15, 3.15, 1.38, 1.3, 0.2976584),
    2: (1.96, 1.34, 0.74, 1.94, 0.2981603),
    3: (3.02, 0.28, 1.38, 1.3, 0.3044286),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.71419, -0.018713, -6.2148e-05, -0.0005906, -0.00052016),
    17: (-2.2656, -0.0011298, -0.0014836, -0.0028468, -0.0007517),
}  # fmt: skip


def rows(d5, d11, d14, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (8.2029, 0.3, 1.84666),  # 1
        (4.4892, 1.48, 1.60311),
        (-43.4681, 0.04, None),
        (3.5123, 0.72, 1.6968),
        (8.668, d5, None),  # 5
        (7.0409, 0.1, 1.883),
        (1.2364, 0.5417, None),
        (-1.9027, 0.1, 1.6968),
        (2.2563, 0.22, None),
        (3.0019, 0.32, 1.84666),  # 10
        (-34.088, d11, None),
        (0.0, 0.22, None),
        (3.0542, 0.52, 1.58313),
        (-6.0637, d14, None),
        (2.9936, 0.1, 1.84666),  # 15
        (1.3464, 0.84, 1.58313),
        (-3.2823, d17, None),
        (0.0, 1.06, 1.51633),
        (0.0, d19, None),  # 19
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
