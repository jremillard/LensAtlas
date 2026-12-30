"""Viewfinder, 4 elements, 52.1 to 50.27 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d9
    1: (2.56, 1.55),
    2: (0.7, 4.01),
    3: (4.35, 0.7),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (2.57764, 1.28915e-06, -1.26118e-08, -2.55424e-10, 1.04289e-12),
    8: (-1.03529, 1.90417e-05, -1.04443e-07, 5.92133e-12, 6.92071e-13),
    10: (0.903262, -4.21397e-05, -3.83091e-08, -1.7595e-11, -3.99358e-12),
    12: (-9.33807, 1.88814e-07, 1.25533e-07, -5.13665e-10, -1.27776e-12),
}  # fmt: skip


def rows(d7, d9):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.6, None),  # 1
        (0.0, 1.0, 1.58306),
        (0.0, 3.3, None),
        (0.0, 83.25, 1.51633),
        (0.0, 0.52, None),  # 5
        (-668.731, 1.75, 1.58306),
        (54.163, d7, None),
        (26.782, 4.68, 1.5247),
        (-91.305, d9, None),
        (19.444, 5.34, 1.5247),  # 10
        (-72.745, 3.6, None),
        (-57.942, 2.0, 1.49171),
        (13.758, 22.0, None),
        (0.0, 0.0, None),  # 14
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
