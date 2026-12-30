"""Zoom lens, 11 elements, 28.67 to 101.27 mm, f/4 to 8.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d9, d11, d14, d20
    1: (1.53, 12.63, 3.34, 2.46, 13.06, 6.936131),
    2: (1.39, 8.7, 6.09, 4.54, 4.06, 32.20417),
    3: (3.05, 0.8, 8.23, 6.34, 0.79, 64.54699),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (4.18575, -2.16198e-05, -1.03282e-08, -3.75551e-09),
    14: (-2.87992, -7.67224e-05, 1.92183e-07, -5.25309e-10),
}  # fmt: skip


def rows(d2, d4, d9, d11, d14, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (63.941, 2.4, 1.84666),  # 1
        (-448.376, d2, None),
        (-73.061, 1.2, 1.6968),
        (25.948, d4, None),
        (14.694, 0.9, 1.84668),  # 5
        (12.457, 3.5, 1.48749),
        (-30.104, 0.9, 1.84666),
        (-36.674, 1.0, None),
        (0.0, d9, None),
        (-20.078, 1.67, 1.7552),  # 10
        (-229.674, d11, None),
        (-492.615, 1.1, 1.84666),
        (53.475, 4.8, 1.8044),
        (-15.75, d14, None),
        (-23.941, 2.2, 1.80518),  # 15
        (-18.391, 1.03, None),
        (-23.056, 1.3, 1.6968),
        (-31.324, 2.06, None),
        (-20.656, 1.4, 1.7725),
        (865.263, d20, None),  # 20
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
