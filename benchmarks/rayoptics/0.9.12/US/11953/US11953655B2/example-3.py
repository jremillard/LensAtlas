"""Miniature camera lens, 7 elements, 4.11 mm, f/1.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.0779, -0.0050629, 0.016826, -0.045304, 0.070183, -0.066705, 0.039205, -0.01392, 0.002738, -0.00022988),
    2: (-0.4318, -0.033256, 0.16626, -0.30364, 0.33544, -0.23996, 0.1105, -0.031272, 0.0048406, -0.00030255),
    3: (0.0781, -0.13202, 0.35322, -0.61542, 0.67802, -0.49328, 0.23209, -0.066736, 0.010375, -0.00063123),
    4: (-0.017, -0.11035, 0.17481, -0.23796, 0.17887, -0.052707, -0.027482, 0.030071, -0.01097, 0.001625),
    5: (2.8945, -0.004432, 0.03763, -0.014861, -0.019126, 0.067432, -0.070922, 0.038868, -0.011619, 0.0015672),
    6: (-99.0, -0.0027189, -0.063268, 0.27557, -0.62713, 0.92009, -0.84494, 0.47404, -0.14663, 0.019285),
    7: (-8.1758, -0.05459, -0.041262, 0.076498, -0.22005, 0.4056, -0.46136, 0.31385, -0.11706, 0.018363),
    8: (-99.0, -0.11474, 0.024603, 0.064092, -0.27571, 0.38856, -0.29665, 0.13292, -0.033269, 0.0036078),
    9: (-43.1612, 0.016226, -0.30238, 0.71008, -0.93221, 0.72657, -0.35267, 0.10685, -0.018875, 0.0015016),
    10: (-29.6023, 0.024022, -0.32291, 0.60436, -0.61524, 0.36951, -0.13445, 0.029151, -0.0034685, 0.00017462),
    11: (-58.2014, 0.061682, -0.13719, 0.034258, 0.098043, -0.12372, 0.068767, -0.02086, 0.0033445, -0.00022113),
    12: (-6.2313, 0.096, -0.089341, -0.018694, 0.070103, -0.045619, 0.014794, -0.002665, 0.00025548, -1.0201e-05),
    13: (-16.7994, -0.099603, -0.059772, 0.074096, -0.029322, 0.0063559, -0.00083826, 6.7703e-05, -3.1124e-06, 6.2995e-08),
    14: (-0.496, -0.20793, 0.097917, -0.037724, 0.010838, -0.0022427, 0.00031094, -2.6999e-05, 1.348e-06, -3.0551e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.3977, 0.7297, 1.81),  # 1
    (8.1411, 0.04, None),
    (3.4303, 0.24, 1.67),
    (1.7368, 0.1904, None),
    (4.4776, 0.5071, 1.55),  # 5
    (-100.0, 0.3943, None),
    (-16.4114, 0.3857, 1.55),
    (101.7999, 0.1763, None),
    (2.725, 0.25, 1.67),
    (2.4349, 0.2127, None),  # 10
    (5.4326, 0.606, 1.55),
    (-2.1708, 0.3392, None),
    (-4.3598, 0.3, 1.54),
    (2.3006, 0.3647, None),
    (0.0, 0.11, 1.52),  # 15
    (0.0, 0.4, None),  # 16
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
radius, thickness, index = ROWS[12]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[10]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
print(json.dumps(out))
