"""Miniature camera lens, 7 elements, 4.15 mm, f/1.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.0143, -0.0040066, 0.012735, -0.034504, 0.054075, -0.052064, 0.030948, -0.011088, 0.0021983, -0.0001858),
    2: (-0.4456, -0.04328, 0.18515, -0.32931, 0.35206, -0.24013, 0.10367, -0.026733, 0.003576, -0.00017018),
    3: (0.0118, -0.15978, 0.41998, -0.74176, 0.83695, -0.62899, 0.31132, -0.09682, 0.017005, -0.0012717),
    4: (0.0106, -0.13588, 0.23029, -0.33108, 0.2743, -0.11512, -0.0008302, 0.023162, -0.010351, 0.0017231),
    5: (0.0828, -0.014972, 0.078149, -0.14137, 0.25765, -0.32424, 0.27509, -0.14393, 0.041074, -0.0047899),
    6: (1.0, -0.022295, 0.031658, -0.086715, 0.21699, -0.32174, 0.31121, -0.18407, 0.061976, -0.0088326),
    7: (-96.2154, -0.087269, 0.087943, -0.30726, 0.51636, -0.53061, 0.31079, -0.077148, -0.0073171, 0.0054031),
    8: (-86.2976, -0.1432, 0.13863, -0.18278, 0.055454, 0.093832, -0.12679, 0.075329, -0.02381, 0.0031997),
    9: (-62.6618, 0.026524, -0.43892, 1.1026, -1.5924, 1.4011, -0.78674, 0.28171, -0.059443, 0.005628),
    10: (-44.5099, 0.028368, -0.38035, 0.72867, -0.77443, 0.48487, -0.18157, 0.039719, -0.0046366, 0.00021988),
    11: (-28.8388, 0.052908, -0.096107, -0.067968, 0.24036, -0.2429, 0.1306, -0.040401, 0.0067693, -0.00047391),
    12: (-7.0286, 0.096624, -0.071569, -0.085305, 0.15685, -0.10161, 0.034923, -0.0067867, 0.00070647, -3.0703e-05),
    13: (-23.4298, -0.038502, -0.15546, 0.13961, -0.054109, 0.012033, -0.0016483, 0.0001386, -6.6317e-06, 1.4009e-07),
    14: (-0.4983, -0.17943, 0.051658, -0.0048699, -0.0039882, 0.0021799, -0.00055264, 7.8322e-05, -5.859e-06, 1.7883e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.3316, 0.7511, 1.81),  # 1
    (6.6078, 0.05, None),
    (3.0657, 0.24, 1.67),
    (1.6579, 0.1848, None),
    (3.7303, 0.4972, 1.55),  # 5
    (17.7591, 0.3394, None),
    (60.5266, 0.3493, 1.55),
    (17.9405, 0.1994, None),
    (2.977, 0.25, 1.67),
    (2.8026, 0.2414, None),  # 10
    (9.7751, 0.5479, 1.55),
    (-2.013, 0.3048, None),
    (-5.4841, 0.3639, 1.54),
    (2.194, 0.3846, None),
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
