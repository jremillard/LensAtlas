"""Zoom lens, 9 elements, 1 to 2.89 mm, f/2.4 to 4.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d16, d20
    1: (3.23, 0.74, 0.7277221),
    2: (0.74, 2.3, 0.7259873),
    3: (0.3, 3.1, 0.722813),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.0343194, -0.0203616, 0.00493345, -0.00315447),
    8: (-0.767909, -0.0184587, -0.00591127, -0.00540833, 0.0),
}  # fmt: skip


def rows(d6, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (6.938, 0.3254, 1.6935),  # 1
        (1.814, 0.1472, None),
        (4.6905, 0.1415, 1.77),
        (1.2569, 0.444, None),
        (1.9246, 0.3254, 1.84666),  # 5
        (4.4613, d6, None),
        (0.0, 0.2122, None),
        (2.3116, 0.2264, 1.6935),
        (5.6698, 0.0965, None),
        (1.4815, 0.283, 1.8),  # 10
        (61.7896, 0.0483, None),
        (7.5386, 0.283, 1.83),
        (-4.5462, 0.14, 1.80518),
        (0.9699, 0.283, None),
        (3.9362, 0.2264, 1.60311),  # 15
        (-3.6506, d16, None),
        (5.5818, 0.2405, 1.60311),
        (-7.2676, 0.1095, None),
        (0.0, 0.4839, 1.51633),
        (0.0, d20, None),  # 20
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
