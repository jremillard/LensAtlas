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
    2: (-0.079, 0.000122, -0.00151, 0.00116, -0.00016, -0.00049, 0.0, 0.0),
    3: (35.1466, -0.04969, 0.19895, -0.2232, 0.11665, -0.02394, 0.0, 0.0),
    4: (99.0, -0.07767, 0.30537, -0.3311, 0.17633, -0.0387, 0.0, 0.0),
    5: (1.1944, -0.01386, 0.21075, -0.20011, 0.21021, -0.10881, 0.0, 0.0),
    6: (8.4384, 0.040115, 0.072387, 0.099832, -0.01134, -0.01155, 0.0, 0.0),
    7: (-1.6601, 0.056109, -0.03479, 0.31746, -0.31533, 0.28285, 0.0, 0.0),
    8: (-99.0, -0.1307, -0.4184, 0.29452, 0.18113, -0.28977, 0.0, 0.0),
    9: (-99.0, 0.10044, -0.59602, 0.73001, -0.4176, 0.095158, 0.0, 0.0),
    10: (-99.0, 0.049088, 0.036659, -0.02779, 0.004265, -5.6e-06, 0.0, 0.0),
    11: (-99.0, -0.07615, 0.20392, -0.115, 0.026777, -0.0024, 0.0, 0.0),
    12: (-59.0626, -0.24549, 0.18184, -0.09834, 0.0342, -0.00628, 0.000515, -1.0951e-05),
    13: (-99.0, -0.16058, 0.066488, -0.01433, -0.00333, 0.002878, -0.00069, 6.0583e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.6025, None),  # 1
    (1.5382, 0.9482, 1.55),
    (-19.6359, 0.05, None),
    (38.2514, 0.23, 1.67),
    (3.2613, 0.3582, None),  # 5
    (4.3785, 0.2236, 1.55),
    (2.6492, 0.4573, None),
    (-7.8831, 0.23, 1.55),
    (33.5598, 0.05, None),
    (21.0806, 0.2911, 1.65),  # 10
    (-20.0, 1.2436, None),
    (-3.7981, 0.5581, 1.55),
    (500.0, 0.2605, None),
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
