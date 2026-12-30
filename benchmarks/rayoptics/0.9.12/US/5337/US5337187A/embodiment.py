"""Zoom lens, 13 elements, 36 to 103 mm, f/3.6 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d19, d25
    1: (2.285, 14.399, 3.028, 41.122),
    2: (9.236, 10.27, 2.183, 47.324),
    3: (13.128, 8.209, 1.779, 50.475),
    4: (16.289, 6.496, 1.507, 53.018),
    5: (19.971, 4.295, 1.19, 56.186),
    6: (23.354, 2.011, 1.119, 59.138),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -3.439e-06, -6.965e-08, 4.212e-10, -1.669e-12),
}  # fmt: skip


def rows(d5, d12, d19, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (113.125, 1.5, 1.86074),  # 1
        (58.096, 8.0, 1.5186),
        (-132.377, 0.1, None),
        (33.865, 3.8, 1.6516),
        (57.386, d5, None),  # 5
        (52.18, 1.5, 1.67025),
        (12.729, 5.1, None),
        (-25.386, 1.1, 1.7481),
        (33.461, 2.3, 1.86074),
        (164.298, 0.1, None),  # 10
        (26.737, 1.9, 1.80458),
        (48.903, d12, None),
        (0.0, 1.0, None),
        (48.706, 3.5, 1.5186),
        (-40.457, 0.1, None),  # 15
        (20.794, 6.2, 1.50137),
        (-21.868, 3.0, 1.80384),
        (64.235, 5.6, None),
        (0.0, d19, None),
        (-2358.593, 4.5, 1.65844),  # 20
        (-23.264, 0.1, None),
        (78.078, 3.3, 1.6228),
        (-53.919, 2.4, None),
        (-19.264, 1.2, 1.79631),
        (-205.722, d25, None),  # 25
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
out["bf_5"] = focus(lens)
table = rows(*POSITIONS[6])
lens = build(table)
out["f_6"] = focal_length(lens)
out["bf_6"] = focus(lens)
print(json.dumps(out))
