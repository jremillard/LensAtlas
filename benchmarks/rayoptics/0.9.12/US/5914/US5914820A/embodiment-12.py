"""Zoom lens, 12 elements, 72.5 to 48.3 mm, f/2.97 to 2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12, d16, d26
    1: (3.0, 24.817, 20.0, 9.313801),
    2: (20.559, 12.364, 26.0, 9.313524),
    3: (41.978, 2.5, 32.0, 9.31388),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, -1.1631e-06, -2.4968e-11, -5.5642e-13),
}  # fmt: skip


def rows(d6, d12, d16, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (497.208, 3.0, 1.62041),  # 1
        (52.33, 8.0, None),
        (100.495, 2.5, 1.62041),
        (45.614, 4.0, None),
        (67.94, 8.0, 1.5834),  # 5
        (648.311, d6, None),
        (56.862, 5.0, 1.62041),
        (471.054, 3.0, None),
        (75.752, 3.0, 1.80518),
        (36.084, 2.0, None),  # 10
        (41.292, 5.0, 1.62041),
        (-180.515, d12, None),
        (56.375, 6.0, 1.80518),
        (89.956, 5.0, None),
        (-875.09, 3.0, 1.7856),  # 15
        (50.545, d16, None),
        (-211.092, 2.5, 1.80518),
        (130.13, 4.0, None),
        (-2977.875, 8.0, 1.62041),
        (-55.499, 0.1, None),  # 20
        (116.254, 7.0, 1.62041),
        (-521.01, 0.1, None),
        (54.182, 7.0, 1.62041),
        (119.123, 5.0, None),
        (0.0, 40.0, 1.5168),  # 25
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
