"""Zoom lens, 9 elements, 1 to 7.6 mm, f/1.85 to 2.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d20
    1: (0.11, 2.4, 1.114715),
    2: (2.32, 0.2, 1.105724),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, 0.04278, 0.0, 0.0),
    13: (0.0, -0.02381, 0.01087, -0.01194),
    18: (0.0, -0.0007678, 0.0016, -0.02103),
}  # fmt: skip


def rows(d5, d11, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (6.585, 0.1562, 1.80518),  # 1
        (2.975, 0.5833, 1.60311),
        (-311.492, 0.0417, None),
        (2.815, 0.4167, 1.7725),
        (7.929, d5, None),  # 5
        (2.843, 0.125, 1.883),
        (0.912, 0.4739, None),
        (-1.275, 0.125, 1.56873),
        (1.325, 0.0949, None),
        (1.683, 0.2917, 1.84666),  # 10
        (22.414, d11, None),
        (0.0, 0.2188, None),
        (3.761, 0.5, 1.58313),
        (-4.456, 1.0, None),
        (2.886, 0.1458, 1.84666),  # 15
        (1.292, 0.0098, None),
        (1.34, 0.875, 1.58313),
        (-2.537, 0.8333, None),
        (0.0, 0.8333, 1.51633),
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
print(json.dumps(out))
