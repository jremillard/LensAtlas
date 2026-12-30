"""Miniature camera lens, 6 elements, 4.09 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.21067, -0.01699, 0.078771, -0.24746, 0.33585, -0.19392, 0.0, 0.0),
    3: (-5.6569, -0.077776, -0.12742, 0.67762, -1.1106, 0.80436, -0.23147, 0.0),
    5: (-90.0, -0.073328, -0.023323, 0.75794, -1.5114, 1.2892, -0.38145, 0.0),
    6: (-25.675, 0.00052741, 0.087884, 0.17598, -0.45486, 0.35743, 0.00082134, 0.0),
    7: (-89.994, -0.2366, 0.45042, -2.5429, 6.8301, -10.414, 8.2898, -2.6002),
    8: (-16.435, -0.14887, 0.21562, -0.87785, 1.6806, -1.8291, 1.0625, -0.23565),
    9: (-4.1629, 0.0038475, 0.08923, -0.10692, 0.046517, -0.0064329, 0.0, 0.0),
    10: (-1.679, 0.025395, -0.0095194, 0.0049179, 0.055155, -0.054968, 0.019007, -0.002298),
    11: (-7.3615, -0.10796, 0.040729, -0.032408, 0.0082337, -0.0005943, -0.00087087, 5.8567e-05),
    12: (-23.154, -0.058209, -0.0021011, 0.0091179, -0.010066, 0.0045659, 0.00029787, -1.3752e-05),
    13: (-90.0, -0.28589, 0.16516, -0.057829, 0.015191, -0.0027791, 0.00026734, -1.2035e-05),
    14: (-12.489, -0.16547, 0.094166, -0.040983, 0.012568, -0.0024608, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.35, None),  # 1
    (1.455, 0.577, 1.544),
    (9.02, 0.028, None),
    (0.0, 0.025, None),
    (-19.098, 0.24, 1.64),  # 5
    (7.04, 0.399, None),
    (23.261, 0.313, 1.64),
    (21.169, 0.406, None),
    (-1.704, 0.412, 1.544),
    (-1.19, 0.05, None),  # 10
    (3.012, 0.32, 1.64),
    (2.363, 0.401, None),
    (3.534, 0.38, 1.544),
    (1.557, 0.4, None),
    (0.0, 0.175, 1.517),  # 15
    (0.0, 0.619, None),  # 16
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
radius, thickness, index = ROWS[4]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[10]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
radius, thickness, index = ROWS[12]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
print(json.dumps(out))
