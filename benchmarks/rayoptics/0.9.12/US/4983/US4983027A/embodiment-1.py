"""Zoom lens, 11 elements, 36.2 to 100 mm, f/4.6 to 8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d15, d20
    1: (2.0, 13.396, 7.226926),
    2: (8.063, 7.614, 22.01298),
    3: (16.062, 2.511, 40.62275),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (0.0, -0.00025261, 1.3264e-06, -1.4389e-07, -7.782e-11, 3.0283e-12),
    16: (0.0, 7.3124e-05, 4.6162e-07, -1.325e-08, 1.7648e-10, -8.2995e-13),
}  # fmt: skip


def rows(d5, d15, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (47.881, 1.5, 1.84666),  # 1
        (27.384, 2.7, 1.5168),
        (110.966, 0.15, None),
        (18.135, 2.8, 1.5168),
        (48.373, d5, None),  # 5
        (-54.486, 1.1, 1.7725),
        (10.994, 0.423, None),
        (11.23, 1.8, 1.84666),
        (31.443, 3.0, None),
        (55.293, 1.6, 1.4914),  # 10
        (-28.507, 1.446, None),
        (-30.403, 1.0, 1.80518),
        (26.093, 0.296, None),
        (24.091, 3.7, 1.671),
        (-11.62, d15, None),  # 15
        (-20.457, 2.5, 1.4914),
        (-17.75, 1.95, None),
        (-12.665, 1.5, 1.7545),
        (75.931, 2.5, 1.84666),
        (-170.741, d20, None),  # 20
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
