"""Microscope built into a smartphone, 1x, embodiment 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.16  # no value depends on it
DISTANCE = 1.35  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-1.0, -0.0412, 0.00263, 0.000419, 0.00012, -4.67e-05, 3.66e-06, 0.0),
    4: (-11.8, -0.0167, 0.000693, 0.000712, -4.52e-05, -1.63e-05, 2e-06, 0.0),
    5: (-2.89, 0.00975, -0.0208, 0.00482, -0.000119, -0.000503, 6.8e-05, 0.0),
    6: (-1.8, 0.0188, -0.0561, -0.00205, 0.00631, -0.00114, 4.56e-05, 0.0),
    7: (-0.474, 0.0188, 0.0354, -0.0129, -0.0261, 0.0257, 0.0148, -0.0141),
    8: (-1.0, 0.083, 0.138, -0.138, 0.0639, 0.554, -0.603, 0.0),
    10: (-3.68, -0.0101, -0.035, -0.0432, -0.0266, -0.0827, -0.00073, -0.000767),
    11: (0.998, -0.0652, -0.0542, -0.0291, -0.0216, -0.0521, -0.00158, 0.00353),
    12: (0.986, -0.0497, -0.0177, 0.00996, -0.0149, 0.0249, 0.000186, -0.00165),
    13: (-82.8, 0.0127, -0.00684, 0.00132, 0.000584, 0.000757, -7.62e-05, 0.0001),
    14: (-8.37, -0.0227, 0.0247, -0.0075, -0.000385, -0.000653, 1.71e-05, 0.000108),
    15: (-1.34, -0.00985, 0.00286, -4.76e-05, 0.000739, 0.000211, 8.69e-05, 0.0),
    16: (-9.9, -0.0142, 0.00142, -0.000218, -9.9e-07, -1.03e-06, -1.19e-07, 0.0),
    17: (-5.46, -0.0133, 0.000486, -4.64e-05, 4.29e-06, 2.36e-07, 1.17e-08, 0.0),
    18: (-3.57, -0.0176, -0.000275, 3.04e-05, 3.56e-06, 5.05e-07, 0.0, 0.0),
    19: (-4.04, -0.021, 0.000474, -2.86e-05, -4.14e-06, -4.18e-07, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.4, 1.52),  # 1
    (0.0, 1.3, None),
    (13.1, 1.35, 1.53),
    (-1.8, 0.133, None),
    (1.02, 0.345, 1.63),  # 5
    (0.508, 0.967, None),
    (1.28, 1.03, 1.52),
    (5.2, 0.321, None),
    (0.0, 0.321, None),
    (2.51, 0.375, 1.54),  # 10
    (-40.7, 0.577, None),
    (-3.85, 0.315, 1.63),
    (-7.23, 0.378, None),
    (-1.54, 0.684, 1.53),
    (-1.25, 0.05, None),  # 15
    (2.26, 0.301, 1.61),
    (1.29, 0.05, None),
    (1.0, 0.627, 1.53),
    (1.22, 0.999, None),
    (0.0, 0.21, 1.52),  # 20
    (0.0, 0.584, None),  # 21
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
