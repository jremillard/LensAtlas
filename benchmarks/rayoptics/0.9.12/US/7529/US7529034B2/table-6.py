"""Zoom projection lens, 12 elements, 15.98 to 30.98 mm, f/2.29 to 3.38. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d7, d9, d20, d24
    1: (2.29, 27.14, 34.0, 0.4958284),
    2: (2.59, 11.85, 43.49, 0.4922469),
    3: (2.74, 0.79, 56.92, 0.4723174),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (3.29127, 3.23052e-05, -8.50257e-08, 1.33452e-09, -8.49431e-12, 2.85875e-14),
    15: (-3.70901, 2.43282e-05, 1.46586e-09, -1.94554e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d9, d20, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (49.948, 2.0, 1.81474),  # 1
        (13.594, 6.39, None),
        (-25.563, 3.42, 1.702),
        (22.1, 5.03, 1.80518),
        (-39.176, 2.76, None),  # 5
        (-13.5, 1.8, 1.8061),
        (-24.665, d7, None),
        (-140.347, 2.73, 1.6968),
        (-31.071, d9, None),
        (24.597, 5.58, 1.497),  # 10
        (-88.532, 0.2, None),
        (36.575, 2.43, 1.497),
        (78.805, 6.33, None),
        (-33.901, 2.0, 1.80139),
        (-72.113, 4.08, None),  # 15
        (-95.092, 2.77, 1.48749),
        (-24.4, 0.2, None),
        (-211.893, 1.4, 1.834),
        (20.018, 5.81, 1.48749),
        (-29.068, d20, None),  # 20
        (53.034, 2.8, 1.80518),
        (0.0, 0.66, None),
        (0.0, 3.0, 1.48745),
        (0.0, d24, None),  # 24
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
