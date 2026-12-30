"""Miniature camera lens, 6 elements, 5.64 mm, f/2.76. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.15073, 0.014642, -0.006777, 0.034777, -0.036521, 0.020143, 0.0),
    3: (19.375, 0.01074, 0.15971, -0.32804, 0.34322, -0.14485, 0.0),
    4: (-49.081, -0.092295, 0.37743, -0.65307, 0.67728, -0.31982, 0.0),
    5: (-0.513, -0.054122, 0.3894, -0.52162, 0.80347, -0.461, 0.0),
    6: (25.942, 0.10154, 0.090921, 0.012872, 0.044461, -0.079466, 0.0),
    7: (8.5348, 0.11837, 0.10854, -0.16226, 0.31892, -0.20711, 0.0),
    8: (0.0, -0.0021207, -0.03369, -0.0080584, 0.0081617, 0.0058784, -0.0084192),
    9: (0.0, -0.036662, 0.0020063, 0.00093315, -0.00026258, 0.00028218, 0.00085362),
    10: (30.885, -0.08573, -0.03588, -0.0083046, 0.02412, -0.0051175, 0.0),
    11: (-11.23, 6.7516e-05, -0.069422, 0.017778, 0.0047569, -0.0017338, 0.0),
    12: (-11.827, -0.11807, 0.086359, -0.046432, 0.012504, -0.0011675, 0.0),
    13: (-44.06, -0.14347, 0.082253, -0.036962, 0.01043, -0.0019011, 0.00017305),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.451, None),  # 1
    (1.415, 0.768, 1.544),
    (-10.702, 0.039, None),
    (10.138, 0.24, 1.639),
    (2.047, 0.42, None),  # 5
    (22.16, 0.27, 1.544),
    (6.44, 0.808, None),
    (-1.82, 0.462, 1.639),
    (-1.835, 0.076, None),
    (-7.89, 0.35, 1.53),  # 10
    (-5.142, 0.368, None),
    (-3.381, 0.35, 1.544),
    (80.989, 0.6, None),
    (0.0, 0.4, 1.517),
    (0.0, 0.227, None),  # 15
]


def build(table, distance=1e10, first=1):
    """first: number of the first row in the lens."""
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
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
radius, thickness, index = ROWS[1]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)], first=2))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
print(json.dumps(out))
