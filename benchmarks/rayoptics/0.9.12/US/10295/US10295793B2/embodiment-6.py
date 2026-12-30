"""Miniature camera lens, 6 elements, 3.98 mm, f/1.96. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-1.0362, 0.013915, 0.13383, -0.38897, 0.68212, -0.7076, 0.39851, -0.10309),
    2: (-6.0966, -0.19368, 0.25283, -0.099102, -0.17073, 0.17783, -0.040815, -0.011598),
    3: (-0.4078, -0.29241, 0.38791, -0.11428, -0.13137, -0.078998, 0.3245, -0.15942),
    4: (0.6635, -0.15645, 0.35194, -0.71917, 1.8098, -2.9149, 2.4652, -0.79145),
    5: (-0.7829, -0.065854, 0.042746, -0.38462, 0.82152, -0.85687, 0.22821, 0.13639),
    6: (-1.0001, -0.090361, 0.14472, -0.28631, -0.026418, 0.44324, -0.43282, 0.14604),
    7: (-0.1029, -0.13211, 0.35833, -0.57432, 0.50424, -0.17823, -0.0059054, 0.011077),
    8: (-1.6741, -0.029373, 0.068637, -0.29099, 0.48098, -0.32661, 0.1002, -0.011627),
    9: (14.5392, 0.35947, -0.66114, 0.67463, -0.51738, 0.26227, -0.0766, 0.009555),
    10: (0.2986, 0.25653, -0.2576, 0.11182, -0.026212, 0.0025112, 9.0864e-05, -2.411e-05),
    11: (-0.8399, -0.22127, 0.057204, -0.0011003, -0.0021129, 0.00043341, -3.6334e-05, 1.1576e-06),
    12: (-1.0287, -0.23461, 0.10952, -0.042758, 0.010677, -0.0015378, 0.0001164, -3.579e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.5345, 0.5716, 1.544),  # 1
    (4.4655, 0.0601, None),
    (3.1223, 0.225, 1.651),
    (2.2442, 0.2865, None),
    (7.7578, 0.4492, 1.535),  # 5
    (-25.1018, 0.2061, None),
    (-3.1544, 0.3031, 1.651),
    (-3.6262, 0.1739, None),
    (16.236, 0.3966, 1.535),
    (-589.4029, 0.2676, None),  # 10
    (2.7403, 0.7343, 1.535),
    (1.5074, 0.6101, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.2358, None),  # 14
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
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[10]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
print(json.dumps(out))
