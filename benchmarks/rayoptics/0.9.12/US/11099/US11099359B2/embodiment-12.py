"""Miniature camera lens, 5 elements, 3.91 mm, f/1.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-2.2857, 0.091199, -0.013433, 0.057278, -0.15869, 0.21103, -0.14755, 0.03374),
    2: (-4.1744, -0.13572, 0.23288, -0.25033, 0.070492, 0.080011, -0.075693, 0.015822),
    3: (-6.0495, -0.17574, 0.45132, -0.52126, 0.35975, -0.07977, 0.0, 0.0),
    4: (0.4371, -0.074586, 0.3394, -0.47318, 0.67963, -0.6725, 0.41565, 0.0),
    5: (-94.5164, -0.11547, -0.066846, 0.20301, -0.76406, 1.2172, -1.1329, 0.51203),
    6: (-99.0, -0.18617, 0.25376, -0.9742, 1.8911, -2.1466, 1.3487, -0.34388),
    7: (-2.4111, -0.25968, 0.32906, -0.82417, 1.3576, -1.0613, 0.38464, -0.052262),
    8: (0.0, -0.21125, 0.25201, -0.54641, 0.77782, -0.53579, 0.17565, -0.022271),
    9: (-42.3597, -0.0059096, 0.070711, -0.14738, 0.087074, -0.02999, 0.007031, -0.00077523),
    10: (-7.4806, -0.039257, 0.23025, -0.24717, 0.11115, -0.024727, 0.0026647, -0.00010881),
    11: (-1.7909, -0.062928, 0.023043, 0.0017791, -0.0016015, 0.00023086, -9.6478e-06, -1.5011e-07),
    12: (-10.6207, -0.10357, 0.055949, -0.024943, 0.007442, -0.0013638, 0.00013441, -5.3449e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.4487, 0.6521, 1.546),  # 1
    (7.785, 0.0713, None),
    (7.0338, 0.2323, 1.666),
    (2.8739, 0.3033, None),
    (15.7983, 0.3212, 1.546),  # 5
    (12.0765, 0.108, None),
    (0.0, 0.3149, 1.645),
    (0.0, 0.369, None),
    (15.4856, 0.5699, 1.546),
    (-1.2299, 0.1781, None),  # 10
    (-2.9158, 0.4, 1.536),
    (1.3866, 0.5275, None),
    (0.0, 0.25, 1.517),
    (0.0, 0.2924, None),
    (0.0, 0.000325, None),  # 15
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
