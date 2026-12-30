"""Zoom lens, 8 elements, 38.897 to 131.1 mm, f/4.33 to 11.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d7, d10, d16
    1: (0.37017, 2.0, 1.33156, 9.0, 7.082689),
    2: (1.51923, 9.46621, 0.70578, 3.66752, 26.714671),
    3: (1.70067, 15.38094, 0.555, 0.95, 59.150868),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 2.6416e-06, 2.9459e-08, 4.7002e-10, -2.3451e-12),
    5: (0.0, -2.0608e-05, -5.3538e-07, 1.098e-08, -1.4641e-10),
    10: (0.0, 8.7152e-05, 1.2204e-08, -3.1142e-09, 4.7041e-11),
    11: (0.0, 8.4612e-05, 5.5309e-07, -7.3453e-09, -1.4465e-11),
    15: (0.0, 3.1681e-05, -9.7381e-08, 9.2552e-10, 3.5899e-11),
}  # fmt: skip


def rows(d2, d4, d7, d10, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (14.7061, 3.05, 1.51633),  # 1
        (-158.1131, d2, None),
        (-60.6963, 1.0, 1.79952),
        (35.1034, d4, None),
        (-28.5115, 1.0933, 1.497),  # 5
        (-49.4509, 0.7993, None),
        (0.0, d7, None),
        (17.3966, 5.5443, 1.84666),
        (10.4518, 5.8476, 1.53996),
        (-16.8542, d10, None),  # 10
        (-13.928, 0.5, 1.7725),
        (-159.6178, 0.2675, None),
        (-86.9727, 3.3785, 1.80518),
        (-17.086, 1.3667, None),
        (-12.5327, 1.5, 1.6968),  # 15
        (-101.4662, d16, None),  # 16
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
