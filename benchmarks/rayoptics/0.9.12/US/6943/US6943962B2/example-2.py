"""Zoom lens, 6 elements, 5.23 to 11.49 mm, f/2.7 to 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.26  # no value depends on it

POSITIONS = {  # d4, d10, d12, d14
    1: (9.35, 2.07, 3.27, 0.9991747),
    2: (4.51, 6.69, 1.84, 0.9992061),
    3: (1.69, 10.24, 1.48, 1.006293),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.823542, 0.000658857, 2.14593e-05, 7.90153e-08),
    6: (-0.348751, -0.000390199, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (26.604, 1.2, 1.6935),  # 1
        (3.586, 1.54, None),
        (5.99, 2.0, 1.76182),
        (11.113, d4, None),
        (0.0, 0.5, None),  # 5
        (3.336, 2.0, 1.58913),
        (7.475, 0.5, 1.76182),
        (3.165, 0.55, None),
        (6.999, 1.6, 1.60311),
        (-11.947, d10, None),  # 10
        (20.535, 1.5, 1.48749),
        (-125.155, d12, None),
        (0.0, 2.7, 1.51633),
        (0.0, d14, None),  # 14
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
