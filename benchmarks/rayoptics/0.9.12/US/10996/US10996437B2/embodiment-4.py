"""Miniature camera lens, 5 elements, 3.45 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-2.5232, 0.018132, 0.10992, -1.0132, 4.6105, -13.227, 23.58, -25.438, 15.171, -3.8398),
    2: (-91.8526, -0.12478, 0.53947, -1.7617, 4.1986, -7.9325, 10.942, -10.162, 5.6487, -1.4309),
    3: (14.1744, -0.19134, 0.94801, -3.7384, 13.19, -35.977, 67.414, -80.13, 54.093, -15.796),
    4: (0.3983, -0.11154, 0.014071, 2.5927, -16.461, 57.373, -122.87, 160.09, -116.14, 35.921),
    5: (71.0717, -0.18622, 0.64698, -5.2025, 26.19, -83.569, 167.94, -206.27, 141.49, -41.295),
    6: (-38.0294, -0.065142, -0.37212, 1.9241, -6.6165, 14.12, -19.091, 15.891, -7.451, 1.5194),
    7: (19.8172, 0.036491, -0.22661, 0.66898, -1.6639, 2.5837, -2.4506, 1.3744, -0.41738, 0.052981),
    8: (-4.2385, -0.031296, -0.19212, 0.47404, -0.65699, 0.57169, -0.29666, 0.088909, -0.014256, 0.00094986),
    9: (0.243, -0.26954, 0.12368, -0.045965, 0.039, -0.023437, 0.0076714, -0.0014054, 0.00013744, -5.6292e-06),
    10: (-5.7118, -0.16725, 0.12691, -0.077664, 0.034188, -0.010464, 0.0021396, -0.0002774, 2.0615e-05, -6.6835e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.847, 0.5538, 1.546),  # 1
    (-17.3737, 0.0595, None),
    (5.2118, 0.3, 1.666),
    (1.9671, 0.23, None),
    (8.8856, 0.4862, 1.546),  # 5
    (-13.8626, 0.4436, None),
    (-6.6872, 0.7458, 1.536),
    (-0.8501, 0.0656, None),
    (37.5502, 0.4287, 1.546),
    (0.7885, 0.3615, None),  # 10
    (0.0, 0.2069, 1.517),
    (0.0, 0.6183, None),  # 12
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
print(json.dumps(out))
