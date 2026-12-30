"""Zoom lens, 9 elements, 38.899 to 170.5 mm, f/4.23 to 12.36. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d12, d18
    1: (2.0, 4.18635, 7.57624, 7.152167),
    2: (7.03771, 3.44383, 5.06826, 18.140573),
    3: (16.83611, 4.09255, 0.76416, 56.976733),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 3.7309e-06, 1.2867e-08, 1.0173e-09, -5.9905e-12),
    5: (0.0, -2.0608e-05, -5.5658e-07, 1.098e-08, -1.4641e-10),
    8: (0.0, -4.2948e-05, -5.8967e-07, 4.3206e-08, -1.3004e-09),
    12: (0.0, 3.5172e-05, -5.0215e-07, -1.9435e-08, 2.9223e-10),
    13: (0.0, 0.00029996, 5.8601e-07, -2.2238e-08, 6.0535e-10),
    16: (0.0, 3.1651e-05, -1.3318e-07, -7.2577e-09, 3.9663e-11),
}  # fmt: skip


def rows(d4, d9, d12, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (15.2499, 3.0, 1.497),  # 1
        (-34.35, 0.1, None),
        (-34.0373, 1.0, 1.788),
        (141.606, d4, None),
        (-23.6404, 0.7704, 1.788),  # 5
        (108.9119, 1.0871, None),
        (0.0, 0.6, None),
        (51.972, 1.0351, 1.72825),
        (-24.8664, d9, None),
        (30.7493, 0.703, 1.80518),  # 10
        (11.2456, 4.0, 1.48749),
        (-12.46, d12, None),
        (-9.3838, 0.7, 1.788),
        (82.3876, 0.1, None),
        (93.994, 3.8, 1.84666),  # 15
        (-18.591, 3.1, None),
        (-10.7107, 0.48, 1.788),
        (-29.594, d18, None),  # 18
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
