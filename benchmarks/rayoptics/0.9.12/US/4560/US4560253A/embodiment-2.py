"""Zoom lens, 7 elements, 68.2 to 36 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13
    1: (0.8, 59.462564),
    2: (17.2, 49.429016),
    3: (41.1, 41.709303),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -3.2454086e-06, -1.6458645e-09, -1.2334671e-11),
}  # fmt: skip


def rows(d5, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (197.705, 2.0, 1.744),  # 1
        (23.754, 5.7, None),
        (32.8, 4.3, 1.71736),
        (86.956, 0.15, 1.52),
        (70.502, d5, None),  # 5
        (35.91, 3.0, 1.67),
        (-210.68, 0.15, None),
        (23.426, 2.8, 1.67),
        (88.401, 4.191, None),
        (-109.921, 4.067, 1.75),  # 10
        (18.693, 4.6, None),
        (892.777, 2.8, 1.6727),
        (-33.382, d13, None),  # 13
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
