"""Zoom lens, 10 elements, 38.899 to 195.501 mm, f/4.538 to 15.767. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d8, d13, d19
    1: (2.0, 0.83701, 9.04819, 7.202),
    2: (4.67508, 0.277, 7.37482, 19.558),
    3: (18.83544, 7.75213, 0.355, 48.98),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -3.1325e-05, -5.9183e-07, 4.7621e-09, -2.3762e-10),
    3: (0.0, -4.6149e-05, -3.3764e-07, 1.8164e-11, -7.5224e-11),
    4: (0.0, -2.0608e-05, -5.5657e-07, 1.098e-08, -1.4641e-10),
    7: (0.0, -5.6017e-05, -8.2392e-08, 1.4472e-09, -4.1085e-11),
    11: (0.0, 0.00014337, 5.5698e-06, -1.9751e-07, 1.1794e-08),
    13: (0.0, -4.3762e-05, -2.1626e-06, 1.0046e-08, -1.937e-09),
    14: (0.0, 0.00038853, 8.9123e-07, -1.2769e-08, 2.298e-10),
    17: (0.0, 8.5322e-05, 9.8306e-08, -4.3369e-09, -4.1004e-12),
}  # fmt: skip


def rows(d3, d8, d13, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (16.2017, 2.9, 1.497),  # 1
        (-19.9744, 1.0, 1.8044),
        (-88490.0, d3, None),
        (-24.4652, 0.7423, 1.497),
        (70.1741, 1.1274, None),  # 5
        (0.0, 0.6, None),
        (25.073, 0.9391, 1.80518),
        (-58.896, d8, None),
        (-30.6068, 0.4, 1.788),
        (7.1455, 2.5, 1.497),  # 10
        (-15.0067, 1.6465, None),
        (-305.2271, 3.0, 1.497),
        (-8.6119, d13, None),
        (-9.6215, 0.7, 1.788),
        (42.3893, 0.1, None),  # 15
        (37.9381, 3.6778, 1.6727),
        (-17.3559, 3.7777, None),
        (-10.4451, 0.77, 1.788),
        (-34.2222, d19, None),  # 19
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
