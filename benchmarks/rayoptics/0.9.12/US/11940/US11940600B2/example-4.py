"""Wide-angle lens, 7 elements, 2.03 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.1  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-31.7803, 0.33018, -0.39318, 0.36035, -0.23922, 0.104, -0.026397, 0.0029349, 0.0, 0.0),
    2: (-10.1526, 0.88564, -1.2483, 1.7322, -1.7359, 0.66952, -0.071862, 0.067738, 0.0, 0.0),
    3: (1.8033, 0.17252, -0.53163, 1.4965, -3.9079, 6.3074, -6.7429, 3.7391, 0.0, 0.0),
    4: (5.3107, 0.1873, -0.35458, 3.9152, -22.12, 76.63, -143.6, 124.57, 0.0, 0.0),
    6: (3.6302, 0.077261, -0.84726, 13.147, -128.87, 761.42, -2778.0, 6078.2, -7307.9, 3713.1),
    7: (4.3228, -0.42038, 0.23807, 1.6974, -21.787, 99.963, -257.29, 405.35, -370.63, 150.3),
    8: (13.7267, -0.88296, 2.4358, -15.204, 80.07, -305.03, 765.08, -1161.3, 963.09, -334.54),
    9: (-46.2958, -0.7134, 3.3533, -14.096, 40.351, -77.191, 98.919, -81.088, 38.189, -7.7928),
    10: (-90.2094, -0.34358, 2.865, -13.557, 38.494, -69.348, 80.589, -58.712, 24.457, -4.463),
    11: (-8.0255, -0.0030679, 0.87017, -5.4842, 17.129, -31.489, 35.476, -24.191, 9.2281, -1.5225),
    12: (-9.0382, -0.050945, 0.61023, -3.9955, 13.298, -24.842, 27.55, -18.068, 6.4898, -0.98817),
    13: (-0.2107, -0.36632, 1.7185, -4.5568, 8.4167, -10.132, 7.8265, -3.7043, 0.96584, -0.10496),
    14: (-8.1903, -0.36346, 0.36218, -0.33016, 0.16055, 0.02245, -0.10247, 0.070446, -0.020675, 0.002246),
    15: (-3.3031, -0.22213, 0.22186, -0.16899, 0.09026, -0.033196, 0.0081791, -0.0012832, 0.00011541, -4.5174e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-2.234, 0.3265, 1.54),  # 1
    (9.0954, 0.2598, None),
    (1.7356, 0.363, 1.64),
    (2.5651, 0.1962, None),
    (0.0, 0.0286, None),  # 5
    (2.9653, 0.6663, 1.55),
    (-2.2387, 0.0817, None),
    (-10.3545, 0.24, 1.67),
    (3.6311, 0.024, None),
    (10.0023, 0.3332, 1.55),  # 10
    (-7.0724, 0.024, None),
    (-9.9467, 0.5972, 1.55),
    (-1.3696, 0.2185, None),
    (1.0536, 0.4391, 1.54),
    (0.6641, 0.5304, None),  # 15
    (0.0, 0.21, 1.52),
    (0.0, 0.521, None),  # 17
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
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
radius, thickness, index = ROWS[13]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[14][0], 0.0, None)], first=14))
print(json.dumps(out))
