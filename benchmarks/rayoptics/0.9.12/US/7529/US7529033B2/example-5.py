"""Projection lens, 16 elements, focal length 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    1: (-0.2, -0.0062163, 0.0056388, -0.00047367, -8.6526e-05, 1.8593e-05, -8.3563e-07, -6.3065e-08, 6.9428e-09, -1.9871e-10, 3.4507e-12),
    2: (-3.7978, -0.0076026, 0.0053017, -0.0004678, -4.2871e-06, -8.2118e-07, -5.3219e-07, 1.3171e-07, 3.8996e-09, -1.7726e-09, 7.7991e-11),
    21: (0.0, 0.0, 0.017564, -0.0013958, 0.00024114, -1.0392e-05, -0.00011566, -1.1849e-05, 1.6492e-05, 0.0, 0.0),
    22: (0.0, 0.0, 0.015726, 0.00016372, -0.00033644, -1.7879e-05, 1.9937e-05, -3.6708e-05, 1.0565e-05, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-12.0424, 1.1598, 1.491),  # 1
    (-43.3808, 1.2223, None),
    (13.4797, 0.7264, 1.835),
    (6.4375, 1.5377, None),
    (11.1153, 0.681, 1.713),  # 5
    (4.8376, 2.278, None),
    (-64.6361, 0.5675, 1.74865),
    (10.3649, 0.7685, None),
    (-98.1907, 0.4557, 1.56592),
    (4.2282, 3.6845, 1.66068),  # 10
    (-4.4278, 0.4086, 1.8),
    (40.5244, 6.9846, None),
    (47.1824, 0.5226, 1.84666),
    (-35.0059, 8.0155, None),
    (0.0, 2.7938, None),  # 15
    (0.0, 3.1208, None),
    (5.611, 1.5362, 1.59978),
    (-2.7198, 0.3859, 1.79997),
    (6.0112, 1.8481, 1.48999),
    (-3.3655, 0.0524, None),  # 20
    (-4.1183, 0.5081, 1.491),
    (-5.6815, 0.052, None),
    (-246.8363, 1.321, 1.48749),
    (-2.7519, 0.2384, 1.8),
    (4.5246, 1.4102, 1.497),  # 25
    (-9.9213, 0.0523, None),
    (11.3833, 1.8121, 1.497),
    (-4.5102, 3.8581, None),
    (0.0, 7.037, 1.5168),
    (0.0, 0.002638125, None),  # 30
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
