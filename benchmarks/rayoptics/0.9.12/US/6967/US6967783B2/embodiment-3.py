"""Zoom lens, 5 elements, 100 to 280 mm, f/3.14 to 4.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10
    1: (387.54, 232.6772),
    2: (28.5, 415.7985),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.3265017, 1.108616e-08, -4.311875e-13, 4.325617e-18, 1.016506e-23),
    2: (-1.3330598, 1.781621e-07, 6.861265e-13, 3.116119e-19, 8.56317e-26),
    6: (0.1215964, -3.632382e-08, -3.762618e-13, -5.284419e-17, 1.366602e-21),
    7: (-3.8841543, 7.528045e-08, 2.05134e-12, 5.079908e-17, 2.216854e-21),
}  # fmt: skip


def rows(d4, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (2238.588, 29.66, 1.50842),  # 1
        (81.523, 85.84, None),
        (161.43, 29.66, 1.74077),
        (211.873, d4, None),
        (0.0, 42.57, None),  # 5
        (113.777, 45.37, 1.50842),
        (-527.853, 28.61, None),
        (0.0, 18.67, 1.834),
        (89.055, 62.81, 1.48749),
        (-183.9, d10, None),  # 10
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
