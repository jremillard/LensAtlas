"""Wide-angle lens, 5 elements, 1.11 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.056  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-8.2535, 0.0078093, -0.00054449, 2.1659e-05, -5.179e-07, 7.1042e-09, -4.3031e-11),
    2: (0.90671, 0.019433, -0.0020406, 0.0012942, -0.00010085, 1.6085e-08, -7.0171e-18),
    3: (99.0, 0.021788, -0.0034258, 0.00056928, -0.00010204, 3.1202e-06, -1.1498e-07),
    4: (0.28357, 0.032803, -0.009681, -0.00024689, -0.0001811, 2.7672e-06, 2.4571e-07),
    5: (0.0041445, 0.0022499, -0.0016875, -0.0006314, -6.8121e-05, 8.1337e-16, -2.4579e-18),
    6: (0.0, -0.00099334, -0.0033648, -0.00076851, 0.00042297, -3.0217e-16, -6.7564e-18),
    8: (1.3701, -0.053855, 0.053107, -0.20335, 0.29135, -0.18291, 0.038463),
    9: (-1.0401, 0.78459, -0.9164, 0.50887, -0.20484, 0.12569, -0.040272),
    10: (-1.78, 0.40965, -0.5977, 0.24072, 0.028318, -0.023096, 0.0),
    11: (-1.0931, 0.050655, 0.015957, -0.014433, 0.0052743, -0.00069639, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-3.171, 1.0, 1.544),  # 1
    (4.882, 1.799, None),
    (71.873, 0.75, 1.544),
    (2.519, 0.34, None),
    (2.655, 2.053, 1.639),  # 5
    (0.0, 1.604, None),
    (0.0, 0.394, None),
    (2.034, 1.491, 1.544),
    (-0.626, 0.07, None),
    (-0.602, 2.099, 1.639),  # 10
    (-1.636, 0.2, None),
    (0.0, 0.3, 1.517),
    (0.0, 1.0, None),
    (0.0, 0.4, 1.517),
    (0.0, 0.1, None),  # 15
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
print(json.dumps(out))
