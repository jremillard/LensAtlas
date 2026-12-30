"""Zoom lens, 12 elements, 1 to 9.51 mm, f/1.4 to 2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d18, d26
    1: (0.15, 3.52, 1.0, 0.7982672),
    2: (1.69, 1.98, 0.54, 1.247714),
    3: (3.23, 0.44, 1.14, 0.6539962),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, -0.0161515, -0.00109657, 0.000696318, -0.000205125),
}  # fmt: skip


def rows(d5, d11, d18, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (8.1279, 0.1967, 1.80518),  # 1
        (3.9275, 0.9016, 1.60311),
        (-16.4802, 0.0328, None),
        (3.0879, 0.3934, 1.6968),
        (5.1475, d5, None),  # 5
        (3.5208, 0.1311, 1.7725),
        (1.1252, 0.5082, None),
        (-1.7734, 0.1311, 1.6968),
        (2.4201, 0.1639, None),
        (2.6919, 0.2787, 1.84666),  # 10
        (35.0345, d11, None),
        (0.0, 0.3279, None),
        (2.3743, 0.7869, 1.58313),
        (-4.8312, 0.0246, None),
        (6.1492, 0.377, 1.65844),  # 15
        (-8.9279, 0.0738, None),
        (-4.6586, 0.1311, 1.834),
        (4.0944, d18, None),
        (3.6198, 0.1311, 1.84666),
        (2.0183, 0.0328, None),  # 20
        (2.2183, 0.6885, 1.48749),
        (-3.2654, 0.0246, None),
        (3.0467, 0.3607, 1.48749),
        (-123.6, 0.9836, None),
        (0.0, 0.6557, 1.51633),  # 25
        (0.0, d26, None),  # 26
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
