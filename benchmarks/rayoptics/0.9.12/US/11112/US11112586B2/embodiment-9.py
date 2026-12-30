"""Miniature camera lens, 7 elements, 4.44 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.0815, -0.013202, 0.020647, -0.062242, 0.089319, -0.079775, 0.042498, -0.013069, 0.0021092, -0.00013505),
    2: (-27.2095, 0.01161, -0.084855, 0.28002, -0.58417, 0.72445, -0.53802, 0.2379, -0.0583, 0.0061364),
    3: (18.1014, 0.024589, -0.072433, 0.23529, -0.52231, 0.67767, -0.51858, 0.23502, -0.059449, 0.0065792),
    4: (-88.684, -0.069903, 0.16395, -0.26071, 0.19173, 0.043228, -0.20696, 0.16995, -0.063069, 0.0093032),
    5: (-0.8783, -0.14674, 0.1876, -0.32219, 0.44589, -0.37247, 0.16353, -0.022639, -0.0074975, 0.0021894),
    6: (0.6321, -0.054836, -0.073341, 0.48273, -1.6265, 3.4051, -4.4125, 3.416, -1.4381, 0.25116),
    7: (69.0806, 0.027202, -0.037143, 0.047415, 0.048744, -0.41332, 0.8671, -0.92005, 0.52197, -0.12509),
    8: (-99.0, -0.0091269, 0.084375, -0.31537, 0.66366, -0.77372, 0.37307, 0.13583, -0.23007, 0.076062),
    9: (-3.1779, -0.078252, 0.027448, -0.17478, 0.39444, -0.54717, 0.32858, 0.021078, -0.12874, 0.044904),
    10: (87.7429, -0.063638, -0.076559, 0.26123, -0.58112, 0.81859, -0.75095, 0.43247, -0.14276, 0.020875),
    11: (1.2285, -0.037732, -0.03346, -0.048871, 0.15424, -0.22602, 0.18908, -0.093607, 0.025391, -0.0028551),
    12: (3.8417, 0.020895, -0.050953, 0.041884, -0.034436, 0.021401, -0.009021, 0.0024586, -0.00038554, 2.5932e-05),
    13: (-0.0095, -0.084421, 0.042478, -0.011203, 0.0024394, -0.0004276, 5.2815e-05, -4.131e-06, 1.8153e-07, -3.3991e-09),
    14: (-0.0192, -0.11124, 0.048516, -0.017299, 0.0043444, -0.00074634, 8.4053e-05, -5.8347e-06, 2.2468e-07, -3.6714e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.9458, 0.7043, 1.55),  # 1
    (7.1673, 0.0311, None),
    (8.9505, 0.3868, 1.55),
    (10.6697, 0.03, None),
    (3.1317, 0.235, 1.67),  # 5
    (2.3135, 0.1475, None),
    (9.4867, 0.3774, 1.54),
    (99.9101, 0.3189, None),
    (-12.9293, 0.406, 1.67),
    (-12.416, 0.3248, None),  # 10
    (140.0423, 0.4396, 1.65),
    (-6.219, 0.868, None),
    (-4.1732, 0.4515, 1.54),
    (3.4107, 0.2831, None),
    (0.0, 0.11, 1.52),  # 15
    (0.0, 0.1859, None),  # 16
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
radius, thickness, index = ROWS[10]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[12]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
print(json.dumps(out))
