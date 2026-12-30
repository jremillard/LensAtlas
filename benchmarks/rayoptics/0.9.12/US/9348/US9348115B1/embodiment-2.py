"""Wide-angle lens, 5 elements, 1.35 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.067  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (9.0, 0.0039066, -0.00015529, 2.1172e-07, 0.0, 0.0, 0.0),
    2: (-0.80589, -0.037492, 0.020396, -0.0054135, 0.0010659, 0.0, 0.0),
    3: (0.36697, -0.034525, 0.029064, -0.013173, 0.0029359, 2.394e-05, -8.4204e-05),
    4: (7.1427, 0.080776, 0.037931, -0.14899, 0.53167, -0.73791, 0.4142),
    6: (12.81, 0.031306, -0.027695, -0.0092393, 0.017239, -0.004655, 0.0),
    7: (-0.39489, 0.091365, -0.032997, 0.0064902, -0.0028234, 0.0030083, 0.0),
    8: (-0.71228, 0.20801, -0.061516, -0.0075331, 0.0092596, -2.1497e-17, 0.0),
    9: (22.002, -0.033954, 0.042078, -0.014912, 0.00035871, -1.9898e-17, 0.0),
    10: (-14.443, -0.025009, 0.015052, -0.006844, 0.0055215, -0.0019265, 0.00020561),
    11: (-4.1933, -0.047133, 0.07014, -0.05016, 0.017069, -0.0023154, 0.00013979),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-100.0, 0.5, 1.544),  # 1
    (1.939, 1.089, None),
    (-4.254, 2.936, 1.714),
    (-2.856, -0.05, None),
    (0.0, 0.599, None),  # 5
    (6.111, 1.226, 1.544),
    (-1.377, 0.501, None),
    (-1.099, 0.45, 1.65),
    (7.755, 0.075, None),
    (3.215, 1.184, 1.535),  # 10
    (-1.369, 0.8, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.1, None),
    (0.0, 0.4, 1.517),
    (0.0, 0.301, None),  # 15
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
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
print(json.dumps(out))
