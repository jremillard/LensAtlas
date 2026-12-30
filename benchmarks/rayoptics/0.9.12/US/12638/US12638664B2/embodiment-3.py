"""Microscope built into a smartphone, 5x, embodiment 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.031  # no value depends on it
DISTANCE = 0.223  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-2.61, 5.19, -19.9, 47.4, -44.4, -21.0, 56.2, 10.6),
    4: (-4.64, 5.47, 4.02, -98.7, 269.0, 106.0, -1040.0, 1420.0),
    6: (-37.9, -0.53, 8.82, -40.6, 36.5, 373.0, 659.0, -8410.0),
    7: (1.73, 0.00612, -50.0, 85.5, 505.0, -2140.0, -6500.0, 39900.0),
    8: (-0.819, 0.616, -63.9, -23.1, 1360.0, 5060.0, -47600.0, -13600.0),
    9: (7.23, 3.72, 7.95, 1.26, -1620.0, 12000.0, 35400.0, 0.0),
    10: (-2.2, 1.15, 23.1, -13.9, 3360.0, -6050.0, 87100.0, 0.0),
    12: (0.0861, -0.00369, -0.00114, -0.00292, 0.000664, 0.000353, -0.000712, 0.0),
    13: (-30.0, 0.00447, 0.00594, -0.00209, -0.00874, -0.00498, 0.00691, 0.0),
    14: (-30.0, 0.00827, 0.0419, -0.0266, -0.0069, 0.00956, 7.35e-05, 0.0),
    15: (-2.3, 0.0227, 0.0544, -0.0329, 0.0242, -0.00122, 0.000294, 0.0),
    16: (8.25, -0.0432, -0.00403, 0.0157, -0.00375, -0.00888, 0.00763, 0.0),
    17: (2.99, -0.0226, 0.00304, 0.00219, -0.000268, -0.000146, 0.000106, 0.0),
    18: (0.307, -0.00854, 0.00267, -0.000687, 4.38e-05, 8.97e-05, 2.9e-07, 0.0),
    19: (-3.57, -0.0359, 0.0103, -0.00205, 0.000362, -3.27e-06, -7.47e-07, 0.0),
    20: (-2.03, -0.0354, 0.0094, -0.000407, -0.000145, 2.68e-05, -1.43e-06, 0.0),
    21: (-21.4, -0.0292, 0.00493, -0.000684, 6.24e-05, -4.4e-06, 1.88e-07, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.105, 1.517),  # 1
    (0.0, 0.134, None),
    (-0.284, 0.154, 1.535),
    (-0.409, 0.0371, None),
    (1.04, 0.293, 1.544),  # 5
    (-2.41, 0.0128, None),
    (0.837, 0.145, 1.635),
    (0.365, 0.125, None),
    (1.03, 0.237, 1.544),
    (-0.75, 0.05, None),  # 10
    (0.0, 0.1, None),
    (1.87, 0.99, 1.545),
    (-12.9, 0.1, None),
    (-77.8, 0.3, 1.632),
    (3.13, 0.52, None),  # 15
    (-7.8, 0.49, 1.632),
    (-5.36, 0.45, None),
    (-3.73, 0.89, 1.545),
    (-1.73, 0.67, None),
    (-3.74, 0.5, 1.545),  # 20
    (3.35, 0.6, None),
    (0.0, 0.15, 1.516),
    (0.0, 0.384, None),  # 23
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
