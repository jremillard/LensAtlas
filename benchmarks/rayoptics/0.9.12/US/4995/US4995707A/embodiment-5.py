"""Zoom lens, 8 elements, 9 to 54 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.45  # no value depends on it

POSITIONS = {  # d3, d5, d7, d16
    1: (2.489, 2.814, 48.935, 13.896187),
    2: (30.903, 8.389, 14.945, 13.896304),
    3: (50.653, 1.085, 2.5, 13.896095),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -1.6601e-05, -8.3828e-08, 1.0232e-10),
    16: (0.0, 0.00019124, 3.6872e-06, -5.1573e-08),
}  # fmt: skip


def rows(d3, d5, d7, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (44.1613, 2.0, 1.80518),  # 1
        (29.3748, 11.9992, 1.56965),
        (-1396.0868, d3, None),
        (-72.4728, 1.4994, 1.883),
        (18.504, d5, None),  # 5
        (25.5094, 2.5, 1.84666),
        (52.2879, d7, None),
        (0.0, 1.4897, None),
        (7.661, 7.1234, 1.7495),
        (13.3898, 1.0, None),  # 10
        (-9.0159, 0.4722, 1.84666),
        (10.6172, 1.5614, None),
        (73.9218, 2.1999, 1.60311),
        (-8.9871, 0.225, None),
        (8.5874, 1.7975, 1.60311),  # 15
        (72.2936, d16, None),  # 16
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
