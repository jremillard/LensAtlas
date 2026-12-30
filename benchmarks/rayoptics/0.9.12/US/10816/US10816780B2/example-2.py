"""Fisheye projection lens with an image inside, 22 elements, 9.7 mm, f/2.5001 to 2.5001. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 33
EPD = 0.49  # no value depends on it

POSITIONS = {  # d12, d16, d48
    1: (2.0038, 6.3621, 9.03286),
    2: (2.0, 6.3659, 9.05591),
    3: (2.0052, 6.3606, 9.02289),
}


def rows(d12, d16, d48):
    """Surfaces 1 to 48: radius (0 is flat), thickness, index."""
    return [
        (63.053, 3.5, 1.8467),  # 1
        (33.988, 13.2347, None),
        (112.9093, 2.5, 1.8042),
        (22.7818, 18.4038, None),
        (-240.9533, 15.0, 1.56865),  # 5
        (-68.7242, 12.7732, None),
        (-109.638, 15.0, 1.71625),
        (-17.3103, 0.6495, None),
        (-16.985, 2.0, 1.84094),
        (380.4398, 1.2214, None),  # 10
        (208.6081, 7.1993, 1.59107),
        (-31.7568, d12, None),
        (157.687, 8.6368, 1.48809),
        (-51.42, 30.2075, None),
        (-32.9631, 5.0, 1.59774),  # 15
        (356.3772, d16, None),
        (-185.3001, 11.9154, 1.8467),
        (-49.9662, 0.2, None),
        (150.6028, 9.2568, 1.8467),
        (-288.9782, 0.2, None),  # 20
        (51.7633, 15.0, 1.8467),
        (82.298, 38.1398, None),
        (-336.9482, 15.0, 1.62948),
        (-46.1085, 1.7469, None),
        (-40.048, 6.1244, 1.79934),  # 25
        (55.0121, 71.8014, None),
        (-1336.5898, 7.8171, 1.8042),
        (-74.7937, 0.2, None),
        (159.0038, 5.2358, 1.81155),
        (-275.3743, 3.1672, None),  # 30
        (-121.2907, 2.0, 1.59229),
        (334.6108, 61.2504, None),
        (0.0, 51.6531, None),
        (158.427, 2.0, 1.80033),
        (69.496, 6.4557, None),  # 35
        (207.4867, 8.5685, 1.55032),
        (-47.0651, 0.9253, None),
        (-47.6147, 2.0, 1.80376),
        (-431.0733, 0.2, None),
        (106.2001, 11.0952, 1.55032),  # 40
        (-52.5466, 0.731, None),
        (-51.2894, 2.5, 1.80414),
        (-94.4238, 0.7917, None),
        (139.577, 6.0315, 1.73004),
        (-227.1972, 0.3009, None),  # 45
        (0.0, 10.0, None),
        (0.0, 95.0, 1.5168),
        (0.0, d48, None),  # 48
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
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
# The patent leaves out the minus sign.
out["f_1"] = abs(focal_length(lens))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = abs(focal_length(lens))
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = abs(focal_length(lens))
print(json.dumps(out))
