"""Projection zoom lens of nine groups, 24 to 49 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it
DISTANCE = 2400.0  # of the object

POSITIONS = {  # d6, d11, d13, d17, d19, d22, d25, d27, d31
    1: (25.6714, 24.3243, 0.7474, 8.9293, 1.7324, 0.8, 1.9256, 0.1, 11.83),
    2: (4.0119, 0.4, 19.151, 1.0, 1.8014, 7.7663, 0.1, 30.0, 11.83),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-10.5858, 2.629052e-05, -4.04548e-08, 4.769098e-11, -3.557968e-14, 1.530504e-17, 0.0),
    2: (-28.8817, 3.020054e-05, -3.417157e-08, 1.457474e-11, 3.353833e-14, -5.673105e-17, -2.368508e-21),
    15: (4.5397, 8.022886e-06, 6.897732e-10, 2.218207e-10, -9.494996e-13, -9.108162e-26, 3.240518e-20),
}  # fmt: skip


def rows(d6, d11, d13, d17, d19, d22, d25, d27, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (-33.4535, 4.0, 1.53504),  # 1
        (-53.548, 0.1, None),
        (46.0444, 1.5, 1.48749),
        (27.946, 15.6877, None),
        (-83.8553, 2.5, 1.53956),  # 5
        (61.3978, d6, None),
        (75.5415, 4.0, 1.7552),
        (324.6645, 1.9333, None),
        (66.0612, 9.8519, 1.74792),
        (-34.4357, 1.2, 1.73153),  # 10
        (-640.599, d11, None),
        (43.4804, 4.5597, 1.62519),
        (-1226.55, d13, None),
        (0.0, 1.785, None),
        (-42.8393, 1.2, 1.59648),  # 15
        (101.4728, 1.2, 1.75066),
        (47.6318, d17, None),
        (504.7599, 3.0388, 1.62365),
        (-27.029, d19, None),
        (-25.1752, 1.2, 1.72466),  # 20
        (78.6625, 4.7496, 1.497),
        (-31.0348, d22, None),
        (-25.4327, 1.2, 1.73043),
        (90.2479, 6.358, 1.497),
        (-33.2087, d25, None),  # 25
        (646.3255, 6.3249, 1.8081),
        (-44.5524, d27, None),
        (47.7, 6.3806, 1.497),
        (15642.84, 5.1, None),
        (0.0, 35.54, 1.516798),  # 30
        (0.0, d31, None),  # 31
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
lens = build(table, distance=DISTANCE)
out["image_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["image_2"] = focus(lens)
print(json.dumps(out))
