"""Zoom lens, 22 elements, 28.8538 to 131.05 mm, f/3.8576 to 6.4925. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d21, d30, d35
    1: (0.5, 17.8824, 5.0323, 3.6895, 14.4999),
    2: (18.207, 8.3315, 2.2114, 12.1563, 22.1976),
    3: (39.7386, 0.5, 1.9791, 18.9384, 33.4008),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 2.42293e-06, 1.01618e-09, 3.21453e-11, -1.80773e-13, 5.64248e-16),
    14: (0.0, -1.86827e-06, -6.67448e-09, 1.03911e-11, 2.23944e-13, 0.0),
    28: (0.0, -4.07547e-07, 5.40812e-08, 1.30501e-11, 2.53614e-12, 0.0),
    33: (0.0, 2.05763e-05, 2.03013e-08, 1.13308e-10, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d14, d21, d30, d35):
    """Surfaces 1 to 37: radius (0 is flat), thickness, index."""
    return [
        (89.8462, 0.8, 1.84666),  # 1
        (65.7289, 5.911, 1.497),
        (337.6738, 0.2, None),
        (63.8867, 5.9429, 1.497),
        (458.7774, d5, None),  # 5
        (53.9382, 0.3, 1.5146),
        (52.459, 1.0, 1.72916),
        (15.3473, 6.1341, None),
        (-62.226, 0.8, 1.61997),
        (17.8218, 4.6461, 1.90366),  # 10
        (245.0341, 4.3861, None),
        (-21.1314, 0.8, 1.7725),
        (-36.9762, 0.2, 1.5146),
        (-36.9762, d14, None),
        (0.0, 1.0, None),  # 15
        (31.1637, 0.8, 2.001),
        (17.6184, 5.1703, 1.497),
        (-15.1437, 0.8, 1.72916),
        (-47.2908, 0.2761, None),
        (30.68, 3.7217, 1.85478),  # 20
        (88.7917, d21, None),
        (116.7715, 4.0481, 1.59282),
        (-23.303, 1.0485, 2.001),
        (-32.3897, 0.3542, None),
        (31.1208, 0.9753, 1.95375),  # 25
        (12.8043, 6.3245, 1.59551),
        (-135.6473, 5.4553, None),
        (-9476.2911, 0.2, 1.5146),
        (7238.2422, 0.8, 1.48749),
        (23.0902, d30, None),  # 30
        (108.9978, 3.8111, 1.51742),
        (-47.6477, 9.8253, None),
        (-19.154, 0.2, 1.5146),
        (-20.9407, 1.0, 1.72916),
        (-45.9597, d35, None),  # 35
        (0.0, 2.5, 1.5168),
        (0.0, 1.0, None),  # 37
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
