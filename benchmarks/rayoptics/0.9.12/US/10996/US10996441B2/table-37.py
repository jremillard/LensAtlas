"""Miniature camera lens, 7 elements, 4.3 mm, f/1.53. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-2.6993, 0.0112, -0.00816, 0.000365, -0.00046, -0.00182, 0.000752, 0.00143, -0.000922, 0.000142),
    2: (-11.3899, 0.0547, -0.224, 0.329, -0.392, 0.391, -0.273, 0.12, -0.0297, 0.00307),
    3: (-8.0197, 0.0725, -0.161, 0.178, -0.162, 0.144, -0.066, -0.00431, 0.0148, -0.00391),
    4: (-0.1788, -0.068, 0.0865, -0.43, 1.21, -1.82, 1.6, -0.818, 0.226, -0.026),
    5: (0.0, -0.095, 0.168, -0.54, 1.5, -2.42, 2.28, -1.24, 0.361, -0.0433),
    6: (-3.4477, -0.0267, 0.0342, 0.0956, -0.358, 0.702, -0.903, 0.722, -0.314, 0.0563),
    7: (0.0, -0.0544, -0.0313, -0.0103, 0.0463, -0.0545, 0.0124, 0.0301, -0.0173, 0.0013),
    8: (-99.0, -0.017, -0.195, 0.611, -1.48, 2.23, -2.12, 1.23, -0.398, 0.0541),
    9: (0.0, -0.0125, -0.124, 0.331, -0.515, 0.443, -0.22, 0.0639, -0.00979, 0.000472),
    10: (-99.0, -0.0575, -0.162, 0.408, -0.505, 0.372, -0.168, 0.046, -0.00697, 0.000443),
    11: (-1.3049, 0.0308, -0.223, 0.334, -0.345, 0.233, -0.1, 0.0265, -0.00384, 0.000233),
    12: (0.0, 0.06, -0.0324, -0.0126, 0.0126, -0.00399, 0.000516, 1.3e-05, -9.66e-06, 6.62e-07),
    13: (-4.0427, -0.478, 0.436, -0.291, 0.132, -0.039, 0.00732, -0.000848, 5.51e-05, -1.54e-06),
    14: (-4.2473, -0.245, 0.198, -0.118, 0.0466, -0.0119, 0.00195, -0.000198, 1.13e-05, -2.81e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.0294, 0.431, 1.54),  # 1
    (2.0122, 0.0947, None),
    (1.8667, 0.6429, 1.55),
    (13.1846, 0.03, None),
    (8.2217, 0.21, 1.67),  # 5
    (3.5749, 0.376, None),
    (10.0308, 0.3091, 1.55),
    (71.8458, 0.2807, None),
    (-13.4467, 0.3358, 1.67),
    (45.4402, 0.2256, None),  # 10
    (2.8256, 0.7055, 1.55),
    (15.1535, 0.2721, None),
    (1.411, 0.3, 1.54),
    (0.89, 0.7811, None),
    (0.0, 0.2495, 1.52),  # 15
    (0.0, 0.106, None),  # 16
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
