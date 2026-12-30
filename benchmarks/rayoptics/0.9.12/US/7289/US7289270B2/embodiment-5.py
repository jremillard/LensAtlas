"""Wide-angle projection lens with room for a mirror, 89 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15
    1: (-1.7782, 0.03016, 0.019561, -0.0019329, -0.002266, 3.3613e-05, 0.00019467, 5.543e-06, -1.0251e-05, -8.984e-07, 4.8637e-07, -1.2113e-08, -3.8161e-10, -5.7893e-10),
    2: (-3.0178, 0.020419, 0.022878, -0.0013898, -0.0018062, -0.00014794, 5.1414e-05, 8.0953e-06, 6.5633e-06, 2.1342e-06, -1.166e-06, -3.0777e-09, -3.5498e-09, 5.1405e-09),
    10: (0.0, 0.0, 0.047729, 0.0, -0.007265, 0.0, 0.0033356, 0.0, 0.0015784, 0.0, -0.00097929, 0.0, 0.0, 0.0),
    11: (0.0, 0.0, 0.045265, 0.0, -0.0052701, 0.0, 0.00014584, 0.0, 0.0043128, 0.0, -0.0016263, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-2.9723, 0.6777, 1.491),  # 1
    (-5.2814, 1.234, None),
    (-29.2016, 0.2598, 1.65844),
    (2.746, 9.1027, None),
    (16.8966, 0.1694, 1.834),  # 5
    (1.7975, 0.4998, 1.7552),
    (-14.3854, 0.9161, None),
    (0.0, 1.0608, None),
    (0.0, 1.1859, None),
    (4.2724, 0.2598, 1.491),  # 10
    (3.1435, 0.3933, None),
    (5.844, 0.7739, 1.48749),
    (-2.1555, 0.113, 1.834),
    (4.534, 0.9016, 1.48749),
    (-2.9775, 0.0226, None),  # 15
    (4.6004, 0.9129, 1.48749),
    (-4.8918, 1.3802, None),
    (0.0, 2.7107, 1.80518),
    (0.0, 4.0164, 1.61272),
    (0.0, 0.0, None),  # 20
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["image"] = focus(lens)
print(json.dumps(out))
