"""Miniature camera lens, 7 elements, 7.2 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.35  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.0522, 0.0011359, -0.001435, 0.0021848, -0.0021564),
    3: (25.0, -0.0035738, 0.0035121, -0.001758, 0.00088933),
    4: (-30.0, 0.011652, 0.0069666, 0.0069492, 0.00030423),
    5: (8.4899, 0.013964, 0.0097227, 0.0059964, 0.0080571),
    6: (12.9372, -0.033967, 0.023605, 0.0014355, -0.01555),
    7: (-2.6555, 0.0080502, -0.010353, -0.012342, -0.009196),
    8: (-5.836, 0.08391, -0.027834, 0.0050557, 0.00024762),
    9: (-30.0, -0.018414, 0.0061896, 0.006017, 0.0010423),
    10: (25.0, -0.088863, -0.024416, -0.000899, -0.0080996),
    11: (25.0, -0.020235, -0.002408, 0.0003978, 0.0006193),
    12: (-10.1878, 0.0068593, -0.000179, -6.03e-05, -2.567e-05),
    13: (-1.7461, 0.017051, -0.007215, 0.00156, -0.00012771),
    14: (-7.3221, -0.013578, 0.0007116, 0.000295, -2.7374e-05),
    15: (-26.6259, -0.014207, -0.001063, 0.0003341, -2.6684e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.5477, None),  # 1
    (1.6767, 0.8347, 1.55),
    (-31.8661, 0.1218, None),
    (-220.428, 0.23, 1.67),
    (3.5556, 0.4301, None),  # 5
    (-4.4766, 0.2927, 1.64),
    (-2.5104, 0.1109, None),
    (-5.3755, 0.2037, 1.55),
    (8.722, 0.456, None),
    (-11.5625, 0.22, 1.55),  # 10
    (-11.6032, 0.9197, None),
    (-4.9057, 0.3534, 1.64),
    (-5.135, 0.9304, None),
    (-2.1762, 0.4767, 1.54),
    (-5.6027, 0.34, None),  # 15
    (0.0, 0.11, 1.52),
    (0.0, 0.3, None),  # 17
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
radius, thickness, index = ROWS[13]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[14][0], 0.0, None)], first=14))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
print(json.dumps(out))
