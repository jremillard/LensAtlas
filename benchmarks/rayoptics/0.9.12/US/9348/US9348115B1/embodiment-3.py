"""Wide-angle lens, 5 elements, 1.28 mm, f/2.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.064  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-99.0, 0.010707, -0.026203, 0.01534, -0.0069839, 0.0017455, -0.00017135),
    4: (10.114, -0.16994, 0.16934, -0.17967, 0.14466, 0.00013152, 0.0),
    6: (-2.8691, -0.23801, 0.16571, -0.44708, 0.27823, 1.9438e-18, 8.2236e-05),
    7: (-0.63741, 0.014606, 0.043584, -0.12842, 0.064993, 1.9428e-18, 0.0),
    8: (-0.87595, 0.24428, 0.0080896, 0.033224, -0.019526, 1.8809e-18, 0.0),
    9: (99.0, -0.033954, 0.012094, -0.00036237, -0.0017578, 3.505e-18, 0.0),
    10: (-5.7412, -0.075569, 0.12814, -0.129, 0.074575, -0.024451, 0.0031759),
    11: (-4.6789, -0.1264, 0.16777, -0.096639, 0.034143, -0.0080794, 0.00089063),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (9.331, 0.75, 1.723),  # 1
    (1.793, 1.529, None),
    (54.364, 2.678, 1.639),
    (-58.713, 0.02, None),
    (0.0, 0.234, None),  # 5
    (2.091, 1.02, 1.535),
    (-1.086, 0.333, None),
    (-0.727, 0.45, 1.639),
    (58.221, 0.137, None),
    (2.19, 1.308, 1.535),  # 10
    (-1.259, 0.6, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.3, None),
    (0.0, 0.4, 1.517),
    (0.0, 0.346, None),  # 15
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
print(json.dumps(out))
