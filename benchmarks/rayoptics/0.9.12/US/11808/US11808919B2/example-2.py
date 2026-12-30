"""Camera lens, 7 elements, 6.14 mm, f/2.09. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26, A28, A30
    1: (-0.83, -0.02, 0.21, -0.95, 2.76, -5.39, 7.28, -6.96, 4.75, -2.31, 0.78, -0.18, 0.03, 0.0, 0.0),
    2: (15.47, -0.07, 0.57, -3.65, 15.04, -41.34, 78.79, -106.79, 104.35, -73.67, 37.22, -13.11, 3.06, -0.42, 0.03),
    3: (16.23, -0.1, 0.65, -4.48, 21.09, -67.1, 148.9, -235.74, 269.41, -222.52, 131.48, -54.14, 14.75, -2.39, 0.17),
    4: (3.9, -0.07, 0.65, -4.94, 24.79, -82.98, 192.85, -319.73, 383.55, -333.8, 208.68, -91.31, 26.53, -4.6, 0.36),
    5: (-94.97, 0.0, -0.17, 0.99, -3.83, 10.22, -19.37, 26.55, -26.55, 19.35, -10.14, 3.72, -0.91, 0.13, -0.01),
    6: (99.0, 0.02, -0.3, 1.42, -4.65, 10.64, -17.45, 20.82, -18.19, 11.61, -5.34, 1.72, -0.37, 0.05, 0.0),
    7: (99.0, 0.04, -0.49, 1.9, -4.94, 8.86, -11.22, 10.21, -6.71, 3.17, -1.05, 0.24, -0.03, 0.0, 0.0),
    8: (94.77, 0.0, -0.15, 0.37, -0.63, 0.71, -0.54, 0.26, -0.07, 0.0, 0.01, 0.0, 0.0, 0.0, 0.0),
    9: (13.99, -0.05, -0.01, 0.06, -0.07, 0.06, -0.03, 0.02, -0.01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-58.84, -0.07, 0.01, 0.02, -0.01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-6.41, 0.02, -0.03, 0.02, -0.01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (-8.72, 0.05, -0.03, 0.01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (-2.03, -0.09, 0.05, -0.02, 0.01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    14: (-17.14, -0.05, 0.02, -0.01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.28849, 0.7633, 1.547),  # 1
    (8.20854, 0.11509, None),
    (6.35935, 0.21, 1.68),
    (3.79882, 0.45821, None),
    (26.99476, 0.42935, 1.642),  # 5
    (-81.29169, 0.30492, None),
    (-64.86509, 0.27801, 1.68),
    (19.19682, 0.35142, None),
    (9.71006, 0.37424, 1.571),
    (15.43466, 0.59445, None),  # 10
    (3.13158, 0.48624, 1.547),
    (10.38317, 1.24176, None),
    (-9.93485, 0.41013, 1.547),
    (3.17888, 0.10286, None),
    (0.0, 0.11, 1.519),  # 15
    (0.0, 0.72, None),  # 16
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
