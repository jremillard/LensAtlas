"""Miniature camera lens, 6 elements, 6.38 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.32  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.13133, 0.013169, -0.0093443, 0.042152, -0.051706, 0.023322, 0.0),
    3: (-25.133, -0.0010013, 0.10976, -0.18963, 0.18647, -0.068709, 0.0),
    4: (-90.0, -0.1189, 0.32327, -0.35207, 0.33698, -0.16222, 0.0),
    5: (1.3083, -0.10944, 0.4482, -0.52139, 1.0735, -0.59598, 0.0),
    6: (13.003, 0.10662, 0.13532, 0.020243, 0.02331, -0.096274, 0.0),
    7: (14.709, 0.12441, 0.14936, -0.28007, 0.48632, -0.39461, 0.0),
    8: (-34.192, -0.037788, 0.020221, 0.00028095, -0.00015557, 0.0012232, 0.0),
    9: (-38.337, 0.034273, 0.012377, 0.0035032, -0.0012182, -0.0006184, 0.0),
    10: (19.029, 0.064857, -0.11021, 0.083555, -0.029892, 0.0055305, -0.00029012),
    11: (25.433, -0.012481, -0.12544, 0.095064, -0.036001, 0.0057438, 9.0034e-06),
    12: (-34.196, -0.3346, 0.34229, -0.17073, 0.041094, -0.0038226, 1.2674e-05),
    13: (-4.6231, -0.20434, 0.2616, -0.13282, 0.035989, -0.0053851, 0.00034624),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.559, None),  # 1
    (1.414, 0.841, 1.544),
    (-6.097, 0.058, None),
    (38.283, 0.274, 1.64),
    (2.278, 0.506, None),  # 5
    (-24.411, 0.24, 1.53),
    (3.81, 1.097, None),
    (-2.06, 0.27, 1.614),
    (-1.904, 0.268, None),
    (-7.118, 0.712, 1.634),  # 10
    (-9.851, 0.168, None),
    (-1.519, 0.25, 1.535),
    (-3.802, 0.25, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.194, None),  # 15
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
