"""Video lens, 10 elements, 1 to 5.7 mm, f/1.85 to 2.62. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d19
    1: (0.13, 1.89, 0.84, 0.554699),
    2: (1.18, 0.84, 0.37, 1.025008),
    3: (1.79, 0.23, 0.84, 0.5520597),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.04927, -0.0043994, -0.0074853),
    17: (0.0, -0.0047561, 0.0067827, -0.11136),
}  # fmt: skip


def rows(d5, d10, d13, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (8.4131, 0.1414, 1.80518),  # 1
        (2.71, 0.5824, 1.60311),
        (-15.678, 0.0333, None),
        (2.4161, 0.3577, 1.804),
        (8.0393, d5, None),  # 5
        (9.604, 0.0832, 1.883),
        (0.7999, 0.3796, None),
        (-1.2229, 0.0832, 1.51742),
        (1.2229, 0.2829, 1.84666),
        (-232.4816, d10, None),  # 10
        (0.0, 0.2, None),
        (1.692, 0.4825, 1.58313),
        (-8.8137, d13, None),
        (2.6582, 0.0832, 1.84666),
        (1.0999, 0.0408, None),  # 15
        (1.2824, 0.624, 1.58313),
        (-2.165, 0.8319, None),
        (0.0, 1.0815, 1.51633),
        (0.0, d19, None),  # 19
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
