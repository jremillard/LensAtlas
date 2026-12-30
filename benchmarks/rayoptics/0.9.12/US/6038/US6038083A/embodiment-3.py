"""Zoom lens, 7 elements, 21.7 to 61.3 mm, f/5.1 to 7.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d14
    1: (3.87, 7.02, 4.218173),
    2: (3.14, 1.02, 37.65415),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (1.3759, -9.3012e-05, 1.5671e-06, 1.52452e-08, -3.54541e-10),
    4: (0.39956, -3.3959e-05, 3.7647e-06, -1.68889e-08, 6.32491e-10),
    8: (3.80057, 0.000162176, 2.50053e-06, -3.44075e-08, 4.49765e-10),
    9: (1.9848, 0.000672103, -6.64761e-07, -3.08624e-08, 5.26069e-10),
    10: (7.23464, 0.000508419, -1.96693e-06, -1.57432e-08, 4.5702e-10),
}  # fmt: skip


def rows(d4, d8, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-11.889, 1.47, 1.84665),  # 1
        (-16.468, 0.1, None),
        (22.635, 2.37, 1.49251),
        (116.515, d4, None),
        (-65.271, 1.79, 1.50226),  # 5
        (-28.153, 0.1, None),
        (23.98, 2.59, 1.49577),
        (-16.027, d8, None),
        (-14.658, 1.45, 1.49023),
        (-22.323, 0.1, None),  # 10
        (-250.18, 1.6, 1.80518),
        (-42.46, 3.34, None),
        (-8.533, 1.07, 1.8155),
        (-55.926, d14, None),  # 14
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
print(json.dumps(out))
