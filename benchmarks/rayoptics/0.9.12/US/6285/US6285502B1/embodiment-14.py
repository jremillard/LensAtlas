"""Zoom lens, 13 elements, 80.2 to 305.9 mm, f/4.6 to 6.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d19, d24
    1: (3.127, 39.082, 24.727, 28.93316),
    2: (51.345, 8.439, 7.153, 73.48132),
    3: (64.591, 1.564, 0.782, 87.283752),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, -6.1121e-06, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -6.9911e-06, 9.5248e-09, -5.1197e-11, -4.8524e-13, 3.8472e-15),
}  # fmt: skip


def rows(d5, d10, d19, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (158.114, 1.955, 1.85),  # 1
        (68.648, 6.255, 1.4931),
        (-154.056, 0.156, None),
        (57.897, 3.597, 1.48749),
        (184.014, d5, None),  # 5
        (-58.146, 0.391, 1.6968),
        (21.988, 2.033, 1.7552),
        (36.559, 2.619, None),
        (41.898, 1.877, 1.618),
        (-157.007, d10, None),  # 10
        (0.0, 1.407, None),
        (-923.532, 1.173, 1.84666),
        (38.53, 2.111, None),
        (189.888, 2.346, 1.5927),
        (-66.538, 1.095, None),  # 15
        (63.084, 1.877, 1.5168),
        (-240.098, 0.078, None),
        (39.252, 3.518, 1.48749),
        (-48.315, d19, None),
        (212.197, 0.938, 1.7545),  # 20
        (27.379, 2.58, None),
        (-171.245, 2.502, 1.67339),
        (-20.48, 0.938, 1.6968),
        (370.701, d24, None),  # 24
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
