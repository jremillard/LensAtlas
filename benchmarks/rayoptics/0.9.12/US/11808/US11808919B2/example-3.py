"""Camera lens, 7 elements, 6.14 mm, f/2.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26, A28, A30
    1: (-0.83, -0.02, 0.19, -0.86, 2.44, -4.62, 6.03, -5.53, 3.58, -1.62, 0.5, -0.1, 0.01, 0.0, 0.0),
    2: (15.73, -0.06, 0.42, -2.64, 10.93, -30.18, 57.66, -78.21, 76.37, -53.83, 27.12, -9.52, 2.21, -0.31, 0.02),
    3: (16.24, -0.08, 0.37, -2.22, 9.87, -29.99, 63.75, -96.7, 105.77, -83.48, 47.03, -18.42, 4.76, -0.73, 0.05),
    4: (3.84, -0.06, 0.42, -2.91, 13.81, -43.57, 95.1, -147.94, 166.68, -136.56, 80.65, -33.48, 9.27, -1.54, 0.12),
    5: (-95.0, 0.0, -0.13, 0.62, -1.83, 3.53, -4.4, 3.22, -0.71, -1.11, 1.35, -0.75, 0.24, -0.04, 0.0),
    6: (99.0, 0.02, -0.35, 1.75, -5.9, 13.71, -22.59, 26.84, -23.2, 14.57, -6.57, 2.07, -0.43, 0.05, 0.0),
    7: (99.0, 0.05, -0.57, 2.39, -6.73, 13.05, -17.95, 17.85, -12.95, 6.85, -2.6, 0.69, -0.12, 0.01, 0.0),
    8: (95.22, 0.0, -0.14, 0.38, -0.7, 0.9, -0.82, 0.53, -0.25, 0.08, -0.02, 0.0, 0.0, 0.0, 0.0),
    9: (13.62, -0.05, 0.0, 0.04, -0.06, 0.05, -0.03, 0.02, -0.01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-69.03, -0.08, 0.02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-6.3, 0.02, -0.02, 0.01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (-1.63, 0.04, -0.02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (-1.29, -0.1, 0.07, -0.03, 0.01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    14: (-19.37, -0.06, 0.03, -0.01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.29153, 0.77274, 1.547),  # 1
    (8.23456, 0.10919, None),
    (6.40025, 0.21, 1.68),
    (3.81715, 0.45841, None),
    (21.37334, 0.41688, 1.642),  # 5
    (-850.29506, 0.32297, None),
    (-71.39633, 0.289, 1.68),
    (19.34188, 0.3523, None),
    (9.74308, 0.37428, 1.571),
    (13.72711, 0.57535, None),  # 10
    (3.08993, 0.49707, 1.547),
    (11.16346, 1.23182, None),
    (-9.63838, 0.41, 1.547),
    (3.13516, 0.1, None),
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
