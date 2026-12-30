"""Zoom projection lens, 14 elements, 21.8 to 31.92 mm, f/1.85 to 2.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d8, d10, d16, d24, d30
    1: (6.4, 31.35, 27.49, 1.66, 0.5, 4.841385),
    2: (6.4, 13.73, 23.86, 10.61, 12.8, 4.838574),
    3: (6.4, 5.19, 17.79, 19.7, 18.33, 4.843988),
    4: (6.62, 30.72, 27.49, 1.66, 0.5, 4.849328),
    5: (6.17, 31.97, 27.49, 1.66, 0.5, 4.84235),
    6: (6.62, 4.55, 17.79, 19.7, 18.33, 4.865605),
    7: (6.17, 5.81, 17.79, 19.7, 18.33, 4.846056),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 4.89e-05, -1.455e-07, 3.812e-10, -4.415e-13, 8.228e-17),
    4: (0.0, 4.265e-05, -1.451e-07, 2.3e-10, 1.996e-13, -1.361e-15),
}  # fmt: skip


def rows(d6, d8, d10, d16, d24, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (36.246, 2.32, 1.805),  # 1
        (20.318, 6.78, None),
        (259.97, 3.08, 1.529),
        (42.461, 10.99, None),
        (-24.883, 1.9, 1.487),  # 5
        (-233.601, d6, None),
        (-245.883, 5.29, 1.834),
        (-44.059, d8, None),
        (52.835, 4.39, 1.834),
        (-1296.399, d10, None),  # 10
        (125.724, 5.26, 1.487),
        (-22.813, 1.5, 1.772),
        (-176.005, 1.95, None),
        (-35.433, 2.27, 1.772),
        (-26.64, 0.5, None),  # 15
        (0.0, d16, None),
        (-89.618, 1.1, 1.698),
        (20.849, 6.41, 1.487),
        (-37.076, 2.45, None),
        (-21.138, 1.4, 1.834),  # 20
        (82.727, 6.53, 1.487),
        (-31.105, 0.5, None),
        (156.359, 8.92, 1.496),
        (-29.459, d24, None),
        (86.271, 4.05, 1.805),  # 25
        (-240.172, 1.5, None),
        (0.0, 32.76, 1.516),
        (0.0, 5.0, None),
        (0.0, 21.0, 1.672),
        (0.0, d30, None),  # 30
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
