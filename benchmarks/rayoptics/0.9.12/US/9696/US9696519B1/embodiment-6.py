"""Wide-angle lens, 5 elements, 1.88 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.094  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-51.42, 0.21127, -0.16122, 0.092565, -0.033359, 0.0049157, 0.0, 0.0),
    2: (20.0, 0.55573, -0.6258, 0.74185, -0.3945, 0.0, 0.0, 0.0),
    4: (-74.85, -0.11867, -0.32695, 0.60112, -2.51, 0.0, 0.0, 0.0),
    5: (-1.3649, -0.044062, 0.055863, -0.79819, 1.3323, -1.1085, 0.0, 0.0),
    6: (-1.2954, -0.39805, 0.39835, -0.24878, 0.036988, 0.016968, 0.0, 0.0),
    7: (-1.5056, -0.39659, 0.4444, -0.31225, 0.12478, -0.022626, 0.0004535, 0.0),
    8: (-4.9986, 0.30712, -0.42682, 0.4462, -0.29023, 0.10817, -0.019819, 0.0011733),
    9: (-0.92503, 0.33264, -0.40747, 0.36777, -0.21223, 0.072987, -0.010387, 0.0),
    10: (-15.125, -0.229, 0.0095703, 0.033828, -0.022585, 0.0085888, -0.0012336, 0.0),
    11: (-3.9176, -0.21423, 0.14216, -0.071977, 0.02465, -0.0053438, 0.00064719, -3.2311e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-2.929, 0.3, 1.544),  # 1
    (90.818, 0.551, None),
    (0.0, 0.025, None),
    (36.192, 0.891, 1.544),
    (-0.898, 0.031, None),  # 5
    (2.476, 0.25, 1.639),
    (1.204, 0.217, None),
    (-5.475, 1.161, 1.544),
    (-0.863, 0.156, None),
    (1.371, 0.3, 1.639),  # 10
    (0.603, 0.45, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.429, None),  # 13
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
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
print(json.dumps(out))
