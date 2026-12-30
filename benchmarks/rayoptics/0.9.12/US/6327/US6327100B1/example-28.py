"""Zoom lens, 11 elements, 38.9 to 195.5 mm, f/4.68 to 15.16. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d5, d7, d10, d15, d21
    1: (0.377, 2.0, 1.02966, 2.06965, 9.83203, 7.124146),
    2: (3.40901, 3.33979, 2.34774, 0.84963, 7.35444, 26.622381),
    3: (0.77, 19.02364, 0.88, 8.86434, 0.55, 52.537204),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -4.2216e-05, -3.4001e-07, 5.2219e-09, -8.2945e-11),
    5: (0.0, -4.9522e-05, -2.2537e-07, 4.3427e-09, -5.4843e-11),
    6: (0.0, -2.0608e-05, -5.5658e-07, 1.098e-08, -1.4641e-10),
    9: (0.0, -4.52e-05, 9.7792e-08, 7.161e-09, -2.1245e-10),
    13: (0.0, 9.4868e-05, 3.2005e-06, -5.4224e-08, 3.8493e-09),
    15: (0.0, -3.3742e-05, -2.1472e-06, 1.8856e-08, -1.2064e-09),
    16: (0.0, 0.00027807, 1.4022e-06, -2.4666e-08, 2.2446e-10),
    19: (0.0, 1.5409e-05, 8.7408e-07, -1.3045e-08, 5.916e-11),
    20: (0.0, -4.1301e-05, 2.1001e-07, -1.955e-09, 2.3273e-11),
}  # fmt: skip


def rows(d2, d5, d7, d10, d15, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (18.3538, 1.15, 1.581244),  # 1
        (30.5183, d2, None),
        (116.7105, 2.455, 1.497),
        (-14.1353, 1.0, 1.801),
        (-40.4249, d5, None),  # 5
        (-23.1325, 0.9, 1.7725),
        (307.8116, d7, None),
        (0.0, 0.6, None),
        (28.543, 1.45, 1.69895),
        (-26.0382, d10, None),  # 10
        (-26.0579, 0.65, 1.788),
        (9.5547, 2.25, 1.497),
        (-20.2569, 0.1, None),
        (45.7262, 4.1, 1.497),
        (-10.5876, d15, None),  # 15
        (-10.8438, 0.73, 1.788),
        (101.3343, 0.05, None),
        (138.1544, 3.0, 1.80518),
        (-22.6461, 3.77, None),
        (-10.7522, 0.55, 1.788),  # 20
        (-34.0, d21, None),  # 21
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
