"""Zoom lens, 13 elements, 39.0148 to 184.2538 mm, f/4.03 to 10.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d11, d19, d25
    1: (2.1456, 5.0951, 2.4777, 18.6071, 7.9276),
    2: (13.1337, 3.0629, 4.5099, 11.0761, 27.9017),
    3: (23.1364, 1.9452, 5.6277, 5.9943, 50.1922),
    4: (29.8573, 1.8932, 5.6796, 1.8932, 75.5528),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-0.6965, -2.11448e-05, -2.10943e-08, -3.40864e-09, 4.21496e-11),
}  # fmt: skip


def rows(d3, d9, d11, d19, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (62.3666, 4.039, 1.48749),  # 1
        (-44.0029, 1.389, 1.84666),
        (-71.5087, d3, None),
        (-37.3341, 1.01, 1.835),
        (22.4608, 0.884, None),  # 5
        (18.7866, 2.966, 1.80518),
        (-59.742, 0.694, None),
        (-22.4443, 1.01, 1.835),
        (301.914, d9, None),
        (484.6795, 2.146, 1.48749),  # 10
        (-19.1613, d11, None),
        (0.0, 2.272, None),
        (-40.8344, 1.262, 1.58518),
        (-63.1068, 0.884, None),
        (27.9496, 3.155, 1.48749),  # 15
        (-15.3979, 1.01, 1.84666),
        (-26.1317, 1.767, None),
        (-35.2952, 1.641, 1.49108),
        (-26.4292, d19, None),
        (-68.6289, 3.282, 1.84666),  # 20
        (-23.409, 0.189, None),
        (-47.9518, 1.262, 1.835),
        (-443.8415, 4.922, None),
        (-15.1363, 1.515, 1.8042),
        (-155.1574, d25, None),  # 25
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
