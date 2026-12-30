"""Zoom projection lens, 12 elements, 17 to 14.4 mm, f/2.49 to 2.32. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.72  # no value depends on it

POSITIONS = {  # d6, d16, d22, d26
    1: (11.646, 4.203, 4.265, 9.291508),
    2: (14.066, 3.229, 2.818, 9.291944),
    3: (17.335, 2.478, 0.3, 9.292205),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.83524, 1.4712e-05, -2.3371e-08, 1.4077e-10, -2.1237e-13),
}  # fmt: skip


def rows(d6, d16, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (42.71, 3.0, 1.5168),  # 1
        (26.781, 3.506, None),
        (26.232, 4.0, 1.5251),
        (16.0, 11.957, None),
        (71.547, 2.0, 1.5168),  # 5
        (16.95, d6, None),
        (42.045, 5.205, 1.71736),
        (-118.294, 8.966, None),
        (-180.832, 2.965, 1.48749),
        (-26.431, 0.858, None),  # 10
        (0.0, 3.327, None),
        (-21.103, 5.269, 1.48749),
        (-11.418, 1.8, 1.744),
        (-22.322, 0.438, None),
        (-86.407, 4.812, 1.63854),  # 15
        (-18.922, d16, None),
        (-19.055, 2.0, 1.80518),
        (105.883, 1.722, None),
        (-84.943, 4.562, 1.62041),
        (-28.266, 0.3, None),  # 20
        (119.352, 5.553, 1.744),
        (-54.424, d22, None),
        (45.545, 5.355, 1.62041),
        (0.0, 2.0, None),
        (0.0, 21.0, 1.5168),  # 25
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
