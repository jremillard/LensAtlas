"""Camera lens, 7 elements, 6.09 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26, A28, A30
    1: (-0.86, 0.0, 0.09, -0.31, 0.55, -0.24, -1.09, 2.81, -3.52, 2.77, -1.46, 0.51, -0.12, 0.02, 0.0),
    2: (15.41, -0.07, 0.46, -2.77, 10.87, -28.35, 51.0, -65.0, 59.54, -39.31, 18.54, -6.09, 1.32, -0.17, 0.01),
    3: (16.23, -0.09, 0.56, -3.8, 18.01, -57.75, 128.96, -204.95, 234.46, -193.35, 113.76, -46.53, 12.56, -2.01, 0.14),
    4: (3.99, -0.04, 0.24, -1.59, 7.3, -21.68, 43.19, -59.13, 56.03, -36.29, 15.38, -3.79, 0.33, 0.06, -0.01),
    5: (-95.0, 0.0, -0.1, 0.39, -0.94, 1.19, -0.11, -2.31, 4.36, -4.41, 2.84, -1.2, 0.32, -0.05, 0.0),
    6: (99.0, 0.01, -0.26, 1.29, -4.36, 10.15, -16.7, 19.76, -16.97, 10.55, -4.7, 1.45, -0.3, 0.04, 0.0),
    7: (99.0, 0.04, -0.54, 2.33, -6.72, 13.23, -18.37, 18.32, -13.24, 6.92, -2.58, 0.66, -0.11, 0.01, 0.0),
    8: (92.99, -0.01, -0.15, 0.49, -1.03, 1.51, -1.57, 1.19, -0.66, 0.27, -0.08, 0.02, 0.0, 0.0, 0.0),
    9: (14.34, -0.06, 0.01, 0.03, -0.06, 0.04, -0.02, 0.01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-88.58, -0.09, 0.03, 0.01, -0.02, 0.02, -0.01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-6.39, 0.01, -0.01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (-2.06, 0.04, 0.0, -0.01, 0.01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (-0.83, -0.11, 0.08, -0.04, 0.01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    14: (-21.99, -0.05, 0.03, -0.01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.30304, 0.76509, 1.547),  # 1
    (8.42496, 0.0993, None),
    (6.28862, 0.21, 1.68),
    (3.83778, 0.46488, None),
    (25.14324, 0.39999, 1.642),  # 5
    (-272.7098, 0.34005, None),
    (-82.16734, 0.27969, 1.68),
    (18.94624, 0.37621, None),
    (9.98619, 0.37957, 1.571),
    (12.1927, 0.56739, None),  # 10
    (2.96631, 0.56695, 1.547),
    (12.41193, 1.15413, None),
    (-10.2752, 0.41, 1.547),
    (2.94704, 0.10675, None),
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
