"""Zoom lens, 6 elements, 9.25 to 52.5 mm, f/1.85 to 2.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d9, d12, d14
    1: (32.862, 1.0, 8.0, 5.0, 18.9797),
    2: (15.888, 17.974, 5.374, 7.626, 18.98201),
    3: (2.0, 31.862, 7.742, 5.258, 18.98232),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -1.3788e-06, -7.9448e-09, 9.0446e-12),
    8: (0.0, -9.7959e-05, -1.5249e-07, -1.5824e-08),
    10: (0.0, -5.4581e-05, 4.2702e-08, -5.0586e-09),
    12: (0.0, -3.787e-06, -7.2498e-08, -1.1686e-09),
}  # fmt: skip


def rows(d4, d8, d9, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (35.726, 1.5, 1.84666),  # 1
        (23.835, 1.4, None),
        (22.918, 4.9, 1.713),
        (310.575, d4, None),
        (-62.106, 1.2, 1.7725),  # 5
        (8.453, 4.8, None),
        (-91.081, 2.0, 1.84666),
        (-25.168, d8, None),
        (0.0, d9, None),
        (31.312, 7.7, 1.618),  # 10
        (-10.261, 1.8, 1.84666),
        (-16.184, d12, None),
        (0.0, 5.0, 1.5168),
        (0.0, d14, None),  # 14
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
