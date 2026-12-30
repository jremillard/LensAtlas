"""Wide-angle lens, 6 elements, 1.19 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.06  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.54515, 0.00048412, -8.1773e-06, 6.522e-08, -3.0017e-10, 8.2309e-13, -1.2541e-15, 8.2719e-19),
    2: (0.0, 0.0012994, 1.7874e-05, -1.5865e-06, 5.3084e-08, -1.0259e-09, 1.1189e-11, -5.1882e-14),
    3: (-1.151, -0.0027029, 8.9714e-05, -6.3135e-06, 2.0459e-07, -2.9061e-09, 1.5658e-11, 0.0),
    4: (-1.0398, 0.037709, -0.012157, 0.0092405, -0.0028604, 0.00034535, -1.4886e-05, -1.4897e-07),
    5: (-1.649, 0.0080369, 0.0016732, -0.0010335, 0.00033479, -6.5171e-05, 5.3631e-06, 0.0),
    6: (86.278, 0.0098344, -0.0029711, 0.00027843, 5.3998e-06, -1.3898e-05, 2.6097e-06, -1.0831e-07),
    8: (-8.3229, 0.0075642, 0.0015135, -0.13602, 0.27583, -0.46361, 0.28752, 0.0),
    9: (-6.4987, -0.15072, -0.13382, 0.2224, -0.28968, 0.21327, -0.056061, 0.0),
    10: (-9.0174, -0.22766, 0.13499, -0.12538, 0.00035469, 0.15087, -0.069058, 0.0),
    11: (0.0, -0.096965, 0.14979, -0.1467, 0.095933, -0.032914, 0.0047323, 0.0),
    12: (-11.026, 0.011316, -0.0047883, 0.0016284, -0.00062467, 0.00012091, -7.417e-06, 0.0),
    13: (-0.5711, 0.04883, -0.0075256, 0.0024225, -0.00061081, 6.2784e-05, -1.5117e-06, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (31.999, 3.231, 1.515),  # 1
    (53.247, 3.91, None),
    (3.364, 2.43, 1.544),
    (0.718, 3.713, None),
    (4.713, 2.104, 1.66),  # 5
    (-22.275, 1.127, None),
    (0.0, 0.046, None),
    (3.885, 0.93, 1.523),
    (-1.614, 0.05, None),
    (-1.624, 0.363, 1.671),  # 10
    (139.749, 0.311, None),
    (2.094, 2.5, 1.523),
    (-1.888, 0.4, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.576, None),  # 15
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
