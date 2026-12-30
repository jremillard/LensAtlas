"""Zoom lens, 7 elements, 38.932 to 150.357 mm, f/4.87 to 13.18. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d15
    1: (1.1008, 14.2953, 8.037763),
    2: (7.9775, 6.6833, 33.560547),
    3: (12.741, 1.7, 82.491222),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.00026828, -2.7784e-06, 3.0856e-08, -5.4288e-11),
    2: (0.0, -0.00028196, -4.5592e-06, 4.5363e-08, 3.8861e-10),
    3: (0.0, 8.1767e-05, -2.3363e-06, -3.9956e-08, 1.3158e-09),
    5: (0.0, -2.0608e-05, -5.5658e-07, 1.098e-08, -1.4641e-10),
    7: (0.0, 0.00023382, 7.9938e-06, -2.3778e-07, -7.5782e-09),
    8: (0.0, 0.00070015, 1.8503e-05, -3.6008e-07, -1.1392e-08),
    11: (0.0, -8.0786e-05, -2.7985e-06, -5.0376e-08, 1.3566e-09),
    12: (0.0, 9.9546e-05, 1.6996e-06, -1.9184e-08, 1.6484e-10),
    13: (0.0, 5.8832e-05, 2.973e-06, -4.179e-08, 2.7766e-10),
    14: (0.0, 4.9265e-05, 3.3879e-06, -5.2267e-08, 3.5031e-10),
}  # fmt: skip


def rows(d4, d11, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (21.871, 2.5, 1.7725),  # 1
        (18.2009, 0.7697, None),
        (93.5382, 2.7, 1.497),
        (-21.3471, d4, None),
        (-161.6639, 0.8119, 1.8044),  # 5
        (15.8782, 0.2, None),
        (8.524, 1.7252, 1.6393),
        (17.0744, 1.25, None),
        (0.0, 0.85, None),
        (-34.6814, 1.65, 1.48749),  # 10
        (-9.157, d11, None),
        (-10.3401, 4.6239, 1.84666),
        (-10.7186, 0.3227, None),
        (-10.6282, 0.8, 1.618),
        (-104.3699, d15, None),  # 15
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
