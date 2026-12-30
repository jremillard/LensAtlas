"""Miniature camera lens, 6 elements, 3.5 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.4716, 0.011595, 0.22831, -1.9058, 10.141, -34.164, 72.693, -94.651, 68.552, -21.149),
    2: (1.6216, -0.19562, 0.16084, 1.074, -4.6725, 6.3674, 6.4746, -34.127, 43.716, -19.694),
    3: (0.0, -0.22665, 0.29939, 1.8694, -10.512, 27.749, -40.267, 26.752, 1.3531, -7.9088),
    4: (-7.1758, -0.0551, 0.7302, -5.5527, 41.088, -189.41, 531.08, -885.33, 807.43, -309.09),
    5: (-62.925, -0.1598, 0.85432, -8.6785, 52.193, -202.78, 494.89, -730.63, 590.59, -197.4),
    6: (86.7202, -0.41549, 1.7087, -7.2992, 21.328, -43.109, 54.524, -38.483, 11.188, 0.6157),
    7: (0.0, -0.76234, 2.1937, -7.6379, 23.545, -55.335, 88.403, -88.716, 50.733, -12.777),
    8: (0.0, -0.60567, 1.37, -4.1268, 10.992, -21.071, 26.58, -20.216, 8.2947, -1.4051),
    9: (12.6087, -0.07354, -0.32681, 1.1089, -2.1328, 2.4009, -1.6902, 0.73077, -0.17485, 0.01753),
    10: (-15.7575, 0.017656, -0.26645, 0.73593, -1.0405, 0.84053, -0.40871, 0.11908, -0.01925, 0.001332),
    11: (-1.2121, -0.4448, 0.42902, -0.20756, 0.062284, -0.01202, 0.001466, -0.0001, 3.66e-06, -3.2e-08),
    12: (-18.5164, -0.24119, 0.21072, -0.12235, 0.047187, -0.01191, 0.00188, -0.00017, 8.13e-06, -1.4e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.3164, 0.4964, 1.55),  # 1
    (4.7619, 0.0495, None),
    (5.2632, 0.21, 1.68),
    (2.8538, 0.2341, None),
    (33.3333, 0.2837, 1.55),  # 5
    (21.5583, 0.105, None),
    (7.1429, 0.21, 1.68),
    (6.9445, 0.3838, None),
    (5.7348, 0.4017, 1.55),
    (-3.2364, 0.6587, None),  # 10
    (-3.8822, 0.315, 1.55),
    (2.0222, 0.3548, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.1871, None),  # 14
]


def build(table, distance=1e10):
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
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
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
print(json.dumps(out))
