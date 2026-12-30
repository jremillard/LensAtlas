"""Wide-angle lens, 7 elements, 1.64 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.081  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, 0.014649, -0.00089635, 3.3009e-05, -4.0556e-07, 0.0, 0.0, 0.0),
    2: (0.9101, 0.010704, 0.00063441, 0.00051263, 0.0, 0.0, 0.0, 0.0),
    3: (-1.3163, 0.03805, -0.037217, 0.0078241, -0.00053307, 0.0, 0.0, 0.0),
    4: (-0.274, 0.073138, -0.035388, -0.026454, 0.0086305, 0.0, 0.0, 0.0),
    8: (-21.6791, 0.028202, 0.18787, -7.476, 45.975, -163.07, 299.83, -235.39),
    9: (4.4615, -0.57844, -0.69823, 14.606, -66.357, 148.7, -170.63, 78.081),
    10: (43.7313, -0.31518, -0.95931, 13.985, -56.141, 116.69, -126.25, 56.13),
    11: (-57.1036, 0.1023, -0.63023, 3.1015, -7.2856, 9.9071, -7.5936, 2.4839),
    12: (-48.7334, -0.018199, -0.24063, 0.34845, -0.091264, 0.0, 0.0, 0.0),
    13: (7.6586, -0.15648, 0.35121, -0.73299, 0.9607, -0.71893, 0.39727, -0.076733),
    14: (-33.0938, -0.47862, -0.095667, 1.0771, -1.8335, 1.4897, -0.56898, 0.082315),
    15: (-0.5362, -0.76124, 0.77023, -0.67949, 0.41116, -0.16382, 0.037974, -0.0038958),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-7.1556, 0.503, 1.54),  # 1
    (5.1071, 0.6712, None),
    (2.8006, 0.4514, 1.54),
    (1.2872, 0.9123, None),
    (4.742, 0.9516, 1.73),  # 5
    (-9.6752, 0.5166, None),
    (0.0, 0.0, None),
    (2.4771, 0.6186, 1.55),
    (-2.0825, 0.025, None),
    (-5.9454, 0.28, 1.68),  # 10
    (4.0195, 0.0925, None),
    (2.9686, 0.4973, 1.55),
    (-3.9025, 0.5636, None),
    (2.5936, 0.4, 1.54),
    (1.1336, 0.1669, None),  # 15
    (0.0, 0.21, 1.52),
    (0.0, 0.64, None),  # 17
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
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
radius, thickness, index = ROWS[13]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[14][0], 0.0, None)], first=14))
print(json.dumps(out))
