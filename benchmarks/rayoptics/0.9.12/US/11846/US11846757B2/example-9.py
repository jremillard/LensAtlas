"""Miniature camera lens, 6 elements, 6.08 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.0789, -2.6e-05, -0.00025, -0.00095, 0.001219, -0.00084, 0.0, 0.0),
    3: (-44.5962, -0.03781, 0.17027, -0.18837, 0.094549, -0.01849, 0.0, 0.0),
    4: (99.0, -0.07544, 0.29206, -0.30075, 0.14931, -0.03055, 0.0, 0.0),
    5: (0.3427, -0.03008, 0.23667, -0.20426, 0.1984, -0.10606, 0.0, 0.0),
    6: (6.8605, 0.021194, 0.13444, 0.045304, -0.01849, 0.005188, 0.0, 0.0),
    7: (-1.9295, 0.043616, 0.007365, 0.30956, -0.41171, 0.33889, 0.0, 0.0),
    8: (30.3232, -0.11059, -0.34304, 0.21292, 0.12908, -0.24254, 0.0, 0.0),
    9: (-99.0, 0.08186, -0.51165, 0.58069, -0.3351, 0.084556, 0.0, 0.0),
    10: (74.9269, 0.070254, -0.00327, 0.001902, -0.00547, 0.001151, 0.0, 0.0),
    11: (-99.0, -0.04493, 0.17004, -0.09419, 0.020392, -0.00163, 0.0, 0.0),
    12: (-19.4938, -0.20637, 0.13025, -0.06359, 0.017174, -0.0006, -0.00052, 6.4381e-05),
    13: (99.0, -0.18753, 0.10873, -0.05055, 0.013022, -0.00108, -0.00023, 4.2285e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.6159, None),  # 1
    (1.5546, 0.96, 1.55),
    (-18.1815, 0.05, None),
    (39.6703, 0.23, 1.67),
    (3.2495, 0.3454, None),  # 5
    (4.7563, 0.2342, 1.55),
    (2.7008, 0.4355, None),
    (-8.1957, 0.23, 1.55),
    (-500.0, 0.05, None),
    (15.7404, 0.2743, 1.65),  # 10
    (-33.9594, 1.3429, None),
    (-3.4755, 0.4878, 1.55),
    (1000.0, 0.2605, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.3995, None),  # 15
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
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
print(json.dumps(out))
