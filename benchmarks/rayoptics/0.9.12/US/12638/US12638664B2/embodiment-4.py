"""Microscope built into a smartphone, 6x, embodiment 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.034  # no value depends on it
DISTANCE = 0.223  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-2.61, 5.19, -19.9, 47.4, -44.4, -21.0, 56.2, 10.6),
    4: (-4.64, 5.47, 4.02, -98.7, 269.0, 106.0, -1040.0, 1420.0),
    6: (-37.9, -0.53, 8.82, -40.6, 36.5, 373.0, 659.0, -8410.0),
    7: (1.73, 0.00612, -50.0, 85.5, 505.0, -2140.0, -6500.0, 39900.0),
    8: (-0.819, 0.616, -63.9, -23.1, 1360.0, 5060.0, -47600.0, -13600.0),
    9: (7.23, 3.72, 7.95, 1.26, -1620.0, 12000.0, 35400.0, 0.0),
    10: (-2.2, 1.15, 23.1, -13.9, 3360.0, -6050.0, 87100.0, 0.0),
    12: (0.034, 0.00251, 0.00231, -0.00113, -0.001, 6.22e-06, 0.0, 0.0),
    13: (-1.0, -0.00982, 0.0124, -0.00575, 0.002, 0.0, 0.0, 0.0),
    14: (-20.0, -0.0358, 0.0228, -0.0073, 0.000674, 0.0, 0.0, 0.0),
    15: (-4.45, -0.00199, 0.0186, -0.00559, 0.00134, 0.0, 0.0, 0.0),
    16: (-1.0, -0.0242, 0.00278, -0.00313, 0.000915, -3.87e-06, -8.79e-05, 2.24e-05),
    17: (3.1, -0.0261, 0.00544, -0.00122, 0.000119, 0.0, 0.0, 0.0),
    18: (-1.99, -0.00168, -0.00165, -0.000133, 7.52e-07, 1.66e-06, 0.0, 0.0),
    19: (-1.0, 0.0294, -0.00709, 0.000571, -1.52e-05, -1.86e-07, 0.0, 0.0),
    20: (-20.0, -0.0434, 0.00634, -0.000354, 7.34e-06, 0.0, 0.0, 0.0),
    21: (-4.76, -0.03, 0.00467, -0.000528, 2.15e-05, 8.04e-07, -5.49e-08, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.105, 1.5167),  # 1
    (0.0, 0.134, None),
    (-0.284, 0.154, 1.5348),
    (-0.409, 0.0371, None),
    (1.04, 0.293, 1.5441),  # 5
    (-2.41, 0.0128, None),
    (0.837, 0.145, 1.6355),
    (0.365, 0.125, None),
    (1.03, 0.237, 1.5441),
    (-0.75, 0.05, None),  # 10
    (0.0, 0.05, None),
    (2.37, 0.644, 1.544),
    (50.0, 0.232, None),
    (7.37, 0.432, 1.632),
    (2.69, 0.908, None),  # 15
    (-13.4, 1.34, 1.544),
    (-4.61, 0.9, None),
    (6.26, 0.55, 1.544),
    (100.0, 0.444, None),
    (3.23, 0.55, 1.544),  # 20
    (1.5, 1.0, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.166, None),  # 23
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
