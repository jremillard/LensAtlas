"""Miniature camera lens, 6 elements, 2.501 mm, f/2.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-37.642, 0.018245, -0.0027376, 0.00031005, -2.2043e-05, 8.7511e-07, -1.4243e-08, 6.7578e-12, 0.0, 0.0),
    2: (1.8197, 0.12056, -0.065763, 0.10264, 0.017799, -0.25213, 0.36954, -0.24954, 0.082892, -0.010849),
    3: (-90.0, -0.091729, 0.3587, -5.2139, 39.774, -186.88, 542.83, -945.94, 903.63, -364.74),
    4: (35.315, -0.33458, 0.43405, -0.70736, 0.71082, 0.10725, -1.2648, 1.5047, -0.76875, 0.14783),
    5: (-6.308, -0.20306, 0.33405, -0.53821, 0.66466, -0.5522, 0.29848, -0.10012, 0.018869, -0.0015233),
    6: (-5.1907, 0.037376, -0.42165, 0.86219, -1.0881, 0.88085, -0.45473, 0.14371, -0.02517, 0.0018687),
    7: (-84.851, -0.095704, -0.26167, 0.55993, -0.5471, 0.31488, -0.1042, 0.014754, 0.00084052, -0.00034421),
    8: (-24.914, -0.10539, -0.0059218, 0.077934, -0.05493, 0.019729, -0.0043426, 0.00060144, -4.7427e-05, 1.5655e-06),
    9: (-3.7396, -0.11468, 0.14467, -0.1119, 0.046457, -0.011268, 0.0016683, -0.00014913, 7.4004e-06, -1.5641e-07),
    10: (-3.7672, -0.16599, 0.21241, -0.14917, 0.060394, -0.015036, 0.0023413, -0.00022207, 1.171e-05, -2.6248e-07),
    11: (-8.2828, -0.059218, -0.15373, 0.15103, -0.066875, 0.017371, -0.0027742, 0.00026571, -1.3914e-05, 3.0493e-07),
    12: (-1.0492, -0.23701, 0.078691, -0.018414, 0.0032819, -0.00041807, 3.4616e-05, -1.723e-06, 4.634e-08, -5.1528e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-4.499, 1.118, 1.5267),  # 1
    (3.907, 0.837, None),
    (191.308, 0.899, 1.5444),
    (-7.028, 0.111, None),
    (2.439, 1.151, 1.5267),  # 5
    (-2.763, 0.04, None),
    (7.032, 0.274, 1.67),
    (2.738, 0.451, None),
    (1.628, 0.529, 1.5346),
    (1.99, 0.95, None),  # 10
    (1.617, 0.384, 1.64),
    (1.353, 0.28, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.619, None),  # 14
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
