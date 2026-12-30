"""Zoom lens, 7 elements, 39.2 to 111.5 mm, f/3.6 to 10.24. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d14
    1: (11.69, 11.67221),
    2: (8.33, 21.56318),
    3: (1.85, 75.89643),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 5.777e-05, 3.386e-07, 2.875e-09, 0.0),
    10: (0.0, 7.221e-05, 3.289e-07, 1.267e-09, 1.935e-11),
}  # fmt: skip


def rows(d9, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (28.45, 1.8, 1.64768),  # 1
        (63.65, 1.09, None),
        (-23.68, 1.5, 1.84665),
        (-55.69, 3.98, None),
        (-104.45, 2.0, 1.48749),  # 5
        (-22.27, 0.1, None),
        (-97.7, 3.0, 1.48749),
        (-15.01, 0.5, None),
        (0.0, d9, None),
        (-44.13, 0.05, 1.52421),  # 10
        (-110.0, 2.83, 1.68893),
        (-24.34, 3.75, None),
        (-10.73, 1.3, 1.804),
        (-61.58, d14, None),  # 14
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
