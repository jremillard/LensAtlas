"""Zoom lens, 7 elements, 6.12 to 29.4 mm, f/2.65 to 6.18. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.31  # no value depends on it

POSITIONS = {  # d4, d12, d14, d18
    1: (25.2, 2.75, 1.55, 1.004666),
    2: (6.33, 11.52, 3.41, 1.013546),
    3: (1.2, 26.25, 5.2, 1.004764),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.21, -0.00020239, 5.1004e-07, -7.9229e-08, 4.0844e-10),
    6: (-14.9562, 0.00081913, -1.1768e-05, 6.3499e-07, 7.1785e-09),
    7: (-0.1019, 0.00017201, 1.3606e-05, -2.6313e-07, 3.2648e-08),
    11: (0.0, -0.0002657, -4.0829e-06, -1.1997e-07, 0.0),
    13: (0.0, -0.0011368, 6.023e-05, -7.5498e-07, 1.6295e-08),
    14: (0.0, -0.0013803, 8.3402e-05, -1.8808e-06, 4.7716e-08),
}  # fmt: skip


def rows(d4, d12, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (-61.9579, 1.1, 1.768),  # 1
        (7.5815, 2.5, None),
        (14.4505, 2.1372, 1.84666),
        (45.3315, d4, None),
        (0.0, 0.8, None),  # 5
        (13.8143, 1.75, 1.6935),
        (-283.9706, 0.1, None),
        (6.8697, 2.794, 1.48749),
        (36.8382, 3.1, 1.84666),
        (5.9376, 2.9948, None),  # 10
        (8.5549, 2.9, 1.8061),
        (12.5272, d12, None),
        (34.1994, 2.1173, 1.58313),
        (-31.9012, d14, None),
        (0.0, 0.95, 1.54771),  # 15
        (0.0, 0.6, None),
        (0.0, 0.5, 1.51633),
        (0.0, d18, None),  # 18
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
