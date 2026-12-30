"""Zoom lens for a video camera, 10 elements, 1 to 9.69 mm, f/1.66 to 2.96. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d11, d15, d18, d22
    1: (0.12, 1.45, 0.3, 1.09, 1.19, 0.2198),
    2: (1.21, 0.53, 0.72, 0.74, 1.55, 0.2116),
    3: (2.82, 0.15, 0.17, 1.36, 0.93, 0.197),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    12: (-1.63873, 0.0180363, 0.0110421, 0.0050564, 0.00354063, 0.0),
    13: (-8.38054, 0.00386287, 0.017956, 0.0125788, -0.00148101, 0.0),
    16: (-9.78315, 0.0345232, -0.0308742, 0.0243287, -0.0668163, 0.0581092),
}  # fmt: skip


def rows(d5, d10, d11, d15, d18, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (7.738, 0.19, 1.84666),  # 1
        (3.634, 0.87, 1.696797),
        (-33.635, 0.04, None),
        (3.274, 0.56, 1.696797),
        (7.781, d5, None),  # 5
        (6.963, 0.12, 1.882997),
        (0.82, 0.42, None),
        (-1.206, 0.17, 1.583126),
        (1.206, 0.35, 1.84666),
        (18.707, d10, None),  # 10
        (0.0, d11, None),
        (1.31, 0.82, 1.583126),
        (-3.84, 0.04, None),
        (1.998, 0.13, 1.92286),
        (1.311, d15, None),  # 15
        (2.607, 0.56, 1.583126),
        (-1.887, 0.12, 1.92286),
        (-2.869, d18, None),
        (0.0, 0.38, 1.5168),
        (0.0, 0.15, 1.55232),  # 20
        (0.0, 0.18, 1.55671),
        (0.0, d22, None),  # 22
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
