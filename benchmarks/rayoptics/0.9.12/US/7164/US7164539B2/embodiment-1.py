"""Zoom lens, 6 elements, 6.25 to 17.25 mm, f/2.9 to 4.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.31  # no value depends on it

POSITIONS = {  # d4, d10
    1: (16.93, 6.36),
    2: (10.64, 8.87),
    3: (2.89, 17.38),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (0.3768198, -0.00011297385, 0.0010626017, -0.00027248054, -5.4556828e-06, 8.4524491e-06, 1.303765e-07, -2.5312792e-07, 1.9750514e-08),
    2: (0.0110541, -0.00026336681, 0.0011715835, -0.00042952706, 1.1259434e-05, 6.885123e-06, 4.6507584e-07, -1.915954e-07, -9.995576e-09),
    9: (-2.424456, 0.0, 0.0010273544, 0.0, -7.2795666e-05, 0.0, -8.5429785e-06, 0.0, -2.6079221e-08),
    10: (-4.894691, 0.0, 0.0035289284, 0.0, -5.1741885e-05, 0.0, -6.2610772e-06, 0.0, -2.2016626e-08),
}  # fmt: skip


def rows(d4, d10):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (167.0997, 1.1, 1.80348),  # 1
        (5.9421, 2.51, None),
        (9.6462, 2.07, 1.92286),
        (17.7149, d4, None),
        (0.0, 0.5, None),  # 5
        (6.134, 3.4, 1.744),
        (-6.134, 0.56, 1.72825),
        (9.0753, 0.88, None),
        (6.2072, 1.43, 1.50842),
        (8.1134, d10, None),  # 10
        (45.8165, 1.82, 1.50842),
        (-24.5862, 3.76, None),
        (0.0, 0.85, 1.5168),  # 13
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
