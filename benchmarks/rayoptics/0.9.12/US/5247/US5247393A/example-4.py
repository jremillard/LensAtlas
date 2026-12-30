"""Zoom lens, 10 elements, 1 to 7.6 mm, f/2.25 to 3.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d11, d18
    1: (0.11, 1.59, 0.48, 0.7916888),
    2: (1.94, 0.66, 0.34, 1.179033),
    3: (2.42, 0.14, 0.2, 0.8065353),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, -0.00197151, -0.000308107, -0.000172207),
    12: (0.0, -0.0509175, -0.0903499, 0.223981),
    16: (0.0, 0.265684, 0.358555, 0.207345),
}  # fmt: skip


def rows(d5, d10, d11, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (19.2247, 0.1389, 1.80518),  # 1
        (3.7417, 0.5278, 1.49171),
        (-4.4861, 0.0278, None),
        (2.2375, 0.4028, 1.49171),
        (8.6842, d5, None),  # 5
        (1.7523, 0.0694, 1.834),
        (1.0309, 0.2911, None),
        (-1.3059, 0.0694, 1.7725),
        (0.6634, 0.2917, 1.84666),
        (2.8447, d10, None),  # 10
        (0.0, d11, None),
        (1.1433, 0.6667, 1.49171),
        (-0.8594, 0.0694, 1.84666),
        (-1.4786, 1.2084, None),
        (0.8386, 0.4243, 1.49171),  # 15
        (1.3467, 0.2091, None),
        (-0.9075, 0.0694, 1.84666),
        (-1.3215, d18, None),  # 18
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
