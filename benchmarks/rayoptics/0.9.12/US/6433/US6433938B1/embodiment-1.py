"""Zoom lens, 11 elements, 28.978 to 135.263 mm, f/4.54 to 7.14. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d18, d22
    1: (0.899, 23.41, 11.197, 39.454506),
    2: (17.786, 10.383, 4.68, 57.922001),
    3: (37.727, 1.242, 1.324, 72.15088),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    21: (0.0, -3.7818e-05, -1.1667e-07, 4.0236e-10, -1.6813e-12),
}  # fmt: skip


def rows(d5, d11, d18, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (139.096, 2.7, 1.80518),  # 1
        (59.508, 6.65, 1.48749),
        (-5528.039, 0.2, None),
        (53.461, 5.0, 1.65844),
        (287.987, d5, None),  # 5
        (-2652.243, 1.75, 1.7725),
        (17.393, 4.811, None),
        (-40.39, 1.6, 1.72916),
        (49.193, 0.2, None),
        (32.862, 2.9, 1.80809),  # 10
        (-251.048, d11, None),
        (0.0, 1.0, None),
        (38.941, 2.8, 1.48749),
        (-93.001, 0.2, None),
        (30.801, 2.8, 1.48749),  # 15
        (-244.386, 2.15, None),
        (-46.901, 1.54, 1.84666),
        (-8081.791, d18, None),
        (22.664, 5.0, 1.51633),
        (-50.473, 4.658, None),  # 20
        (89.793, 1.7, 1.75512),
        (24.412, d22, None),  # 22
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
