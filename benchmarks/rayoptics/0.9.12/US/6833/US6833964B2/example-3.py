"""Zoom lens, 7 elements, 5.8 to 16.24 mm, f/2.84 to 4.93. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.29  # no value depends on it

POSITIONS = {  # d6, d12, d16
    1: (15.432, 4.358, 2.514007),
    2: (6.06, 8.885, 2.513769),
    3: (1.876, 14.543, 2.513778),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-2.8821, -6.8466e-05, -2.6229e-05, 3.0039e-06, -1.7573e-07),
    13: (74.3961, -0.00072331, -1.9771e-05, -1.0473e-06, 2.4613e-08),
}  # fmt: skip


def rows(d6, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (26.083, 1.0, 1.8044),  # 1
        (9.8417, 1.8042, None),
        (1857.5031, 1.0, 1.51823),
        (8.5385, 1.1676, None),
        (9.789, 2.0846, 1.80518),  # 5
        (20.6297, d6, None),
        (0.0, 0.4, None),
        (11.2714, 1.63, 1.58313),
        (-22.6904, 0.1, None),
        (7.6838, 2.218, 1.788),  # 10
        (-7.0146, 1.666, 1.6727),
        (3.929, d12, None),
        (109.4427, 2.3, 1.58313),
        (-8.9226, 0.1, None),
        (0.0, 2.17, 1.5168),  # 15
        (0.0, d16, None),  # 16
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
