"""Camera lens, 7 elements, 27.0 mm, f/3.72. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, -0.0003517, -1.7495e-05, -1.1791e-07, -1.3195e-08, 9.7407e-10, 0.0, 0.0, 0.0, 0.0),
    2: (-0.8485, 0.00014738, -6.0275e-05, -3.4457e-06, 1.6967e-07, 3.1165e-09, 0.0, 0.0, 0.0, 0.0),
    3: (0.2321, -0.00058603, -3.0151e-05, 1.9773e-06, 1.8318e-07, -1.3111e-08, 0.0, 0.0, 0.0, 0.0),
    4: (0.2489, -0.0011184, -1.078e-05, 2.208e-06, 4.9268e-07, -3.0208e-08, -6.013e-10, 0.0, 0.0, 0.0),
    5: (-0.0896, -0.00064484, -2.0102e-05, -2.3859e-06, 1.4006e-08, -8.4204e-09, 0.0, 0.0, 0.0, 0.0),
    6: (-14.3695, -0.00069756, 2.0131e-05, -1.0014e-07, -2.8004e-07, 7.2492e-09, 0.0, 0.0, 0.0, 0.0),
    7: (99.0, -0.00053801, -6.2152e-05, 6.2377e-06, 2.3184e-06, -1.6954e-07, 0.0, 0.0, 0.0, 0.0),
    8: (49.083, -9.7137e-05, -0.00010381, -1.5579e-06, 2.2095e-06, -1.8233e-07, 0.0, 0.0, 0.0, 0.0),
    9: (1.6603, 0.00075959, -6.3481e-05, -1.1951e-05, -1.3274e-06, 1.1623e-07, 0.0, 0.0, 0.0, 0.0),
    10: (-99.0, 0.0011228, -4.6947e-05, -6.7384e-06, -5.669e-06, 9.091e-07, -3.9935e-08, 0.0, 0.0, 0.0),
    11: (8.2097, -0.0029679, 0.00078894, -0.0010673, 0.0009054, -0.00050899, 0.00017747, -3.7254e-05, 4.3394e-06, -2.1558e-07),
    12: (-5.7389, -0.0064527, 0.0037128, -0.0048906, 0.0038388, -0.0018521, 0.00055083, -9.8608e-05, 9.7363e-06, -4.0635e-07),
    13: (-64.8317, -0.027621, 0.015451, -0.014375, 0.010388, -0.0049207, 0.0014719, -0.00026837, 2.7124e-05, -1.1573e-06),
    14: (-7.5994, -0.012746, 0.0045675, -0.0036985, 0.0024431, -0.0010321, 0.00026892, -4.222e-05, 3.6489e-06, -1.3137e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (9.2804, 3.0, 1.55),  # 1
    (4.8538, 0.3912, None),
    (5.751, 1.1902, 1.66),
    (5.5193, 0.75, None),
    (5.0471, 3.0, 1.5),  # 5
    (-17.2926, 0.7168, None),
    (68.8407, 0.7446, 1.55),
    (-44.4425, 0.461, None),
    (-14.2013, 3.0, 1.64),
    (68.3127, 3.0738, None),  # 10
    (-11.8659, 1.0497, 1.66),
    (-6.1237, 0.3, None),
    (-8.4236, 0.3192, 1.55),
    (24.609, 9.2933, None),
    (0.0, 0.11, 1.62),  # 15
    (0.0, 0.6001, None),  # 16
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
