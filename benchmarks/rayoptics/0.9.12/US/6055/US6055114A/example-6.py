"""Zoom lens, 16 elements, 28.8 to 194 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d14, d20, d30
    1: (1.5, 6.6289, 46.3869, 25.5054, 37.9299),
    2: (25.3244, 11.5568, 18.7471, 9.1361, 64.342996),
    3: (47.6863, 12.5568, 7.9119, 3.592, 74.031281),
    4: (55.7283, 13.2952, 1.75, 1.1, 75.955471),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (9.01, 4.5067e-07, -1.0441e-09, 1.67211e-12, -9.7339e-16),
    21: (1.1883, -4.55797e-06, -2.0245e-09, -4.4388e-13, -3.99852e-15),
}  # fmt: skip


def rows(d6, d11, d14, d20, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (137.4739, 1.5, 1.84666),  # 1
        (79.7675, 1.0, None),
        (78.3732, 10.8, 1.603),
        (-598.6823, 0.1, None),
        (75.4621, 4.6, 1.6516),  # 5
        (146.9455, d6, None),
        (224.7221, 1.2, 1.7945),
        (31.6589, 7.1, None),
        (-378.7238, 0.9, 1.835),
        (41.4993, 5.0, 1.84666),  # 10
        (0.0, d11, None),
        (-47.6057, 1.0, 1.6485),
        (54.3989, 3.45, 1.84666),
        (290.6579, d14, None),
        (0.0, 0.6, None),  # 15
        (70.4505, 3.5, 1.618),
        (907.3141, 0.1, None),
        (72.1525, 7.8, 1.49782),
        (-50.1018, 1.0, 1.834),
        (-294.3438, d20, None),  # 20
        (87.3203, 3.6, 1.7433),
        (-209.5988, 9.4, None),
        (97.4086, 10.1, 1.49782),
        (-41.5653, 0.1, None),
        (277.9666, 2.3, 1.80518),  # 25
        (30.9389, 7.25, None),
        (72.6771, 4.5, 1.84666),
        (-402.4976, 4.2, None),
        (-45.3072, 1.0, 1.835),
        (-73.7649, d30, None),  # 30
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
print(json.dumps(out))
