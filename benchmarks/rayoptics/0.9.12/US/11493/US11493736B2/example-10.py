"""Miniature camera lens, 7 elements, 3.94 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-4.8387, 0.059248, -0.055226, 0.0, 0.0, 0.0, 0.0),
    2: (-0.9417, -0.055065, -0.018907, -0.016149, -0.0067391, 0.0, 0.0),
    3: (-0.0741, -0.014488, -0.0050824, 0.0078047, 0.0, 0.0, 0.0),
    4: (-99.0, -0.097625, 0.075535, 0.0, 0.0, 0.0, 0.0),
    5: (5.0113, -0.1437, 0.041296, 0.0, 0.0, 0.0, 0.0),
    6: (-3.3182, -0.019067, -0.0009506, 0.0054271, 0.0, 0.0, 0.0),
    7: (31.7087, -0.066865, 0.06123, 0.008448, -0.0061679, 0.0, 0.0),
    8: (52.7379, -0.15716, 0.11406, -0.017867, 0.023502, 0.0, 0.0),
    9: (-61.7984, -0.011475, -0.13357, 0.10543, -0.026109, 0.0, 0.0),
    10: (9.2906, 0.0064618, -0.13405, 0.07643, -0.013213, 0.0, 0.0),
    11: (-99.0001, 0.1579, -0.1891, 0.10428, -0.043243, 0.011226, -0.001191),
    12: (99.0, 0.080634, -0.076047, 0.028008, -0.0062353, 0.00082706, -4.8174e-05),
    13: (-4.9236, -0.13258, 0.0085417, 0.010372, -0.0028494, 0.00029457, -1.1184e-05),
    14: (-3.5192, -0.091088, 0.026799, -0.0058978, 0.00076543, -4.9145e-05, 1.181e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.7068, 0.2815, 1.54),  # 1
    (1.4226, 0.0916, None),
    (1.6294, 0.6073, 1.55),
    (-33.4974, 0.0391, None),
    (4.3021, 0.2789, 1.67),  # 5
    (2.4116, 0.3216, None),
    (-8.3968, 0.2441, 1.54),
    (-8.8188, 0.1806, None),
    (4.178, 0.27, 1.67),
    (5.9876, 0.3052, None),  # 10
    (-14679.4906, 0.6426, 1.55),
    (92.4265, 0.0928, None),
    (2.0026, 0.7227, 1.54),
    (1.3725, 0.3381, None),
    (0.0, 0.21, 1.52),  # 15
    (0.0, 0.4043, None),  # 16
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
radius, thickness, index = ROWS[10]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[12]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
print(json.dumps(out))
