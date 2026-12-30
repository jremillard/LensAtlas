"""Zoom lens, 25 elements, 30 to 300 mm, f/2.73 to 3.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 435.8  # nm
STOP = 29
EPD = 1.0  # no value depends on it

POSITIONS = {  # d13, d20, d23, d28
    1: (1.73, 48.09, 3.61, 11.0),
    2: (21.15, 13.04, 20.5, 9.74),
    3: (33.29, 2.61, 24.21, 4.32),
    4: (48.27, 3.2, 8.04, 4.92),
    5: (50.28, 1.86, 0.99, 11.31),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (-447.183, -3.41573e-08, 6.95903e-11, -3.01106e-14, 8.74198e-18, -1.16539e-21),
    20: (1241.03, -8.60519e-06, -8.07178e-09, 3.65073e-11, -3.1309e-13, 5.43073e-16),
    24: (-0.630935, -2.19754e-06, 4.97043e-10, 8.18618e-13, -3.31318e-15, 3.46072e-18),
}  # fmt: skip


def rows(d13, d20, d23, d28):
    """Surfaces 1 to 44: radius (0 is flat), thickness, index."""
    return [
        (-747.20065, 2.8, 1.749505),  # 1
        (125.76631, 3.04163, None),
        (121.09795, 6.02468, 1.95906),
        (223.06898, 4.38288, None),
        (161.1481, 10.07838, 1.603112),  # 5
        (-692.64259, 6.22734, None),
        (156.14061, 2.5, 1.84666),
        (68.72614, 16.31807, 1.43875),
        (-1940.20499, 9.2376, None),
        (104.43028, 7.81108, 1.43387),  # 10
        (347.95507, 0.2, None),
        (88.6941, 12.35131, 1.618),
        (-678.3197, d13, None),
        (-220.59403, 0.95, 1.729157),
        (17.98371, 6.86337, None),  # 15
        (-44.24768, 0.75, 1.496999),
        (83.56418, 5.64024, 1.85478),
        (-26.08595, 0.64937, None),
        (-24.20632, 1.2, 1.90525),
        (-555.43231, d20, None),  # 20
        (-84.94583, 3.38351, 1.808095),
        (-42.9847, 1.1, 1.90525),
        (-159.97973, d23, None),
        (59.28924, 7.27257, 1.729157),
        (-83.6713, 0.19901, None),  # 25
        (97.62537, 1.1, 1.85478),
        (44.28466, 5.1891, 1.43875),
        (402.63387, d28, None),
        (0.0, 1.9677, None),
        (304.01812, 5.92985, 1.43875),  # 30
        (-43.04074, 1.2, 2.001),
        (177227.77068, 0.6106, None),
        (192.9668, 5.16902, 1.761821),
        (-64.01197, 39.96462, None),
        (-67.90265, 3.35345, 1.43875),  # 35
        (-39.64136, 0.97072, None),
        (51.31321, 8.39605, 1.808095),
        (-40.97481, 0.9, 1.95375),
        (41.20013, 2.94718, None),
        (55.29251, 9.36046, 1.531717),  # 40
        (-25.46809, 1.0, 2.00069),
        (659.07832, 0.16111, None),
        (66.16236, 6.42366, 1.620041),
        (-66.09475, 41.3, None),  # 44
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
print(json.dumps(out))
