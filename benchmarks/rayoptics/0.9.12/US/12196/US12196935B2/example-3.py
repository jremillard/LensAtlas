"""Zoom lens, 17 elements, 51 to 137.4 mm, f/2.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d15, d24, d27, d32
    1: (1.7317, 12.6738, 4.5835, 3.4683, 12.3091, 29.464881),
    2: (28.5482, 9.1723, 1.5647, 8.6585, 7.119, 29.464524),
    3: (41.1913, 1.3, 1.5, 13.9783, 1.7991, 29.464064),
}

ASPHERES = {  # surface: K, A4, A6, A8
    14: (0.0, -3.77793e-06, -2.16177e-09, 1.94118e-11),
    15: (0.0, 8.92318e-06, -2.0976e-09, 2.39209e-11),
    30: (0.0, -7.29476e-07, -2.19744e-08, 8.77e-11),
}  # fmt: skip


def rows(d5, d13, d15, d24, d27, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (105.2785, 1.8, 1.77047),  # 1
        (64.3162, 6.9874, 1.497),
        (-399.319, 0.15, None),
        (54.1632, 6.1609, 1.437),
        (397.9567, d5, None),  # 5
        (1271.461, 0.9, 1.7725),
        (25.369, 3.996, None),
        (-43.3814, 0.9, 1.55032),
        (350.587, 0.15, None),
        (46.1248, 3.1439, 1.92119),  # 10
        (-270.489, 1.5674, None),
        (-43.0197, 0.9, 1.7725),
        (254.3148, d13, None),
        (30.1953, 4.5715, 1.55332),
        (-171.058, d15, None),  # 15
        (40.8986, 4.3056, 1.59282),
        (-102.548, 0.15, None),
        (86.3297, 2.281, 1.55032),
        (1116.683, 1.561, None),
        (0.0, 1.2234, None),  # 20
        (-257.798, 0.9, 1.73037),
        (22.051, 3.1096, None),
        (-138.96, 2.7156, 1.497),
        (-33.5734, d24, None),
        (25.2922, 0.9, 1.73037),  # 25
        (19.0764, 3.4995, 1.61997),
        (78.5849, d27, None),
        (-152.998, 2.4754, 1.77047),
        (-37.6723, 0.9, 1.59201),
        (24.1827, 2.5703, None),  # 30
        (88.8971, 2.9492, 1.48749),
        (-58.5852, d32, None),  # 32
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
