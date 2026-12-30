"""Zoom lens, 7 elements, 36.17 to 103.49 mm, f/3.97 to 11.35. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14
    1: (15.5, 4.390967),
    2: (6.84, 30.914277),
    3: (3.33, 61.66999),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (7.5594, -9.1595e-05, -9.1569e-07, 1.7094e-08, -2.5636e-10, 0.0),
    9: (8.3392, 6.5726e-05, 1.7278e-07, -2.4038e-10, 1.1693e-10, -4.6672e-13),
}  # fmt: skip


def rows(d8, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-31.53, 1.1, 1.6668),  # 1
        (-77.84, 1.1, None),
        (106.56, 2.05, 1.5254),
        (122.04, 5.0, None),
        (33.95, 0.92, 1.834),  # 5
        (17.48, 3.77, 1.5182),
        (-14.24, 1.0, None),
        (0.0, d8, None),
        (-29.68, 2.35, 1.5254),
        (-27.39, 5.04, None),  # 10
        (-26.39, 1.31, 1.5163),
        (-37.75, 3.75, None),
        (-14.5, 1.62, 1.7292),
        (-54.38, d14, None),  # 14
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
