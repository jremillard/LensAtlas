"""Miniature camera lens, 5 elements, 6.45 mm, f/3.01. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.32  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -0.003116, 0.0001998, -4.002e-05, 4.143e-06, 0.0, 0.0),
    2: (-5.458, 0.009844, -0.007737, 0.003355, -0.0008438, 9.244e-05, 0.0),
    3: (-8.922, 0.01146, -0.005176, 0.001341, -0.000195, 0.0, 0.0),
    4: (-1.546, -0.02734, 0.01276, -0.004772, 0.001143, -0.0001348, 0.0),
    5: (0.0, -0.006495, 0.00234, -4.2e-05, 7.978e-05, -2.073e-05, 0.0),
    6: (0.0, -6.994e-06, -0.0005544, -0.0004243, 0.0001825, -8.508e-06, 0.0),
    7: (0.1675, 0.03094, -0.001255, -0.0001434, 3.981e-05, -3.985e-06, 0.0),
    8: (-2.579, 0.002389, 0.00141, 4.826e-05, -4.132e-05, 1.461e-06, 1.361e-07),
    9: (-3.456, -0.01749, 0.001277, -3.048e-05, 0.0, 0.0, 0.0),
    10: (-6.371, -0.008844, 0.0006623, -4.574e-05, 1.45e-06, -1.616e-08, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-23.8381, 2.0814, 1.5346),  # 1
    (-3.2198, 0.4228, None),
    (5.5559, 0.7547, 1.634),
    (2.3033, 0.3485, None),
    (6.5145, 0.7682, 1.5346),  # 5
    (-10.3933, 1.7623, None),
    (-2.7768, 0.6682, 1.5346),
    (-1.7258, 0.2189, None),
    (7.4922, 1.401, 1.5346),
    (1.9993, 0.62, None),  # 10
    (0.0, 0.3, 1.5167),
    (0.0, 1.0383, None),  # 12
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
