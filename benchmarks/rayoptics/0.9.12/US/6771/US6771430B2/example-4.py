"""Zoom lens, 9 elements, 7.4 to 21.3 mm, f/2.8 to 4.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.37  # no value depends on it

POSITIONS = {  # d6, d7, d16, d22
    1: (15.5716, 9.5, 6.7504, 1.027208),
    2: (1.0, 9.5, 13.173, 1.026657),
    3: (1.0, 2.0, 22.6956, 1.019681),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.9, 0.00012731, 1.3432e-06, -7.3559e-09, 1.3054e-10),
    9: (0.0, -0.00011327, -1.12e-06, 1.6579e-08, -7.0021e-10),
    17: (0.0, -2.5282e-05, 1.9286e-06, -4.8517e-08, 5.5036e-10),
}  # fmt: skip


def rows(d6, d7, d16, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (26.0783, 1.5, 1.74014),  # 1
        (7.6961, 5.8, None),
        (-155.8785, 0.9, 1.58913),
        (31.7824, 0.55, None),
        (16.8801, 2.2, 1.80518),  # 5
        (44.0584, d6, None),
        (0.0, d7, None),
        (0.0, 1.9, None),
        (8.8511, 2.45, 1.6935),
        (-166.6376, 0.1, None),  # 10
        (13.4713, 2.3, 1.713),
        (-13.4713, 0.9, 1.8044),
        (6.8062, 0.8, None),
        (22.1392, 0.9, 1.834),
        (6.5885, 2.45, 1.60311),  # 15
        (-34.6543, d16, None),
        (17.0899, 2.4, 1.58313),
        (46.4912, 1.8, None),
        (0.0, 2.76, 1.4585),
        (0.0, 1.441, None),  # 20
        (0.0, 0.5, 1.5168),
        (0.0, d22, None),  # 22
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
