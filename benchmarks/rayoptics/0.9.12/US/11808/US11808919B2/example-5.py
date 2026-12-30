"""Camera lens, 7 elements, 6.01 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26, A28, A30
    1: (-0.9, -0.02, 0.2, -0.86, 2.46, -4.7, 6.16, -5.52, 3.31, -1.23, 0.2, 0.04, -0.03, 0.01, 0.0),
    2: (17.11, -0.02, 0.01, -0.36, 2.59, -9.42, 21.62, -33.77, 37.11, -29.02, 16.07, -6.15, 1.55, -0.23, 0.02),
    3: (16.33, -0.04, -0.1, 1.12, -5.83, 20.21, -48.43, 82.17, -100.08, 87.76, -54.9, 23.9, -6.87, 1.17, -0.09),
    4: (3.48, -0.04, 0.17, -1.05, 4.16, -9.55, 11.74, -3.12, -13.8, 25.13, -22.53, 12.26, -4.11, 0.78, -0.07),
    5: (-94.71, 0.01, -0.15, 0.72, -2.3, 5.03, -7.65, 8.23, -6.31, 3.43, -1.3, 0.33, -0.05, 0.0, 0.0),
    6: (99.0, -0.02, 0.04, -0.16, 0.08, 1.09, -4.09, 7.66, -9.07, 7.23, -3.95, 1.46, -0.35, 0.05, 0.0),
    7: (99.0, 0.02, -0.37, 1.69, -5.1, 10.34, -14.55, 14.54, -10.42, 5.34, -1.93, 0.47, -0.07, 0.01, 0.0),
    8: (91.17, -0.03, -0.01, 0.02, -0.05, 0.09, -0.09, 0.05, -0.01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (13.47, -0.08, 0.06, -0.03, -0.02, 0.06, -0.05, 0.03, -0.01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-95.64, -0.1, 0.08, -0.06, 0.04, -0.02, 0.01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-6.89, 0.01, -0.01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (-5.0, 0.04, -0.02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (-0.96, -0.06, 0.02, -0.01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    14: (-20.11, -0.02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.3405, 0.74555, 1.547),  # 1
    (8.72464, 0.10851, None),
    (6.7378, 0.21, 1.68),
    (4.04021, 0.46098, None),
    (18.53728, 0.38427, 1.642),  # 5
    (343.7002, 0.34399, None),
    (-57.20565, 0.27, 1.68),
    (18.7289, 0.38351, None),
    (10.177, 0.41037, 1.571),
    (9.26311, 0.53719, None),  # 10
    (2.77358, 0.67928, 1.547),
    (13.64237, 1.09911, None),
    (-10.91942, 0.41, 1.547),
    (3.12607, 0.12724, None),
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
