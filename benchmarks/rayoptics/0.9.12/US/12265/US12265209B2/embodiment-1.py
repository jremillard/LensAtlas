"""Microscope built into a smartphone, 2x, embodiment 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.17  # no value depends on it
DISTANCE = 1.35  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-1.0, -0.0412, 0.00263, 0.000419, 0.00012, -4.67e-05, 3.66e-06, 0.0),
    4: (-11.8, -0.0167, 0.000693, 0.000712, -4.52e-05, -1.63e-05, 2e-06, 0.0),
    5: (-2.89, 0.00975, -0.0208, 0.00482, -0.000119, -0.000503, 6.8e-05, 0.0),
    6: (-1.8, 0.0188, -0.0561, -0.00205, 0.00631, -0.00114, 4.56e-05, 0.0),
    7: (-0.474, 0.0188, 0.0354, -0.0129, -0.0261, 0.0257, 0.0148, -0.0141),
    8: (-1.0, 0.083, 0.138, -0.138, 0.0639, 0.554, -0.603, 0.0),
    10: (-0.337, 0.000768, 0.000283, -0.000168, 4.43e-05, -1.37e-05, 8.1e-07, -2.01e-07),
    11: (0.0, -0.000663, -0.00127, 0.000167, -9.46e-05, 2.2e-06, -3.16e-07, 2.71e-07),
    12: (0.0, -0.00218, -0.000554, 0.000174, -7.16e-05, -1.57e-05, 8.72e-06, -5.63e-07),
    13: (-1.95, 0.00179, 0.000316, 0.000469, -0.000221, 3.97e-05, 2.14e-06, -5.33e-07),
    14: (12.8, -0.00929, -0.000215, 0.000459, -0.000204, 2.45e-05, -1.14e-06, 4.85e-07),
    15: (-29.4, -0.0453, 0.0128, -0.00231, 0.000294, -2.31e-05, -1.11e-06, 3.29e-07),
    16: (-6.57, -0.0403, 0.00943, -0.000135, -0.000128, -7.65e-06, 4.27e-06, -3.01e-07),
    17: (-3.74, -0.0187, 0.00318, -0.000109, 4.63e-06, -1.4e-06, 9.23e-08, -1.67e-09),
    18: (-14.1, -0.0183, 0.00137, -2.83e-05, -8.56e-07, 5.03e-08, -7.78e-10, 3.53e-12),
    19: (-5.52, -0.00978, 0.000743, -4.3e-05, 1.31e-06, -6.41e-09, -8.42e-10, 1.78e-11),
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
    (3.37, 0.806, 1.54),  # 10
    (332.0, 0.154, None),
    (15.4, 0.46, 1.64),
    (5.43, 0.818, None),
    (-15.8, 1.16, 1.54),
    (-3.91, 0.508, None),  # 15
    (-1.82, 0.988, 1.64),
    (-2.88, 0.104, None),
    (3.33, 1.68, 1.54),
    (2.96, 1.0, None),
    (0.0, 0.6, 1.517),  # 20
    (0.0, 2.1, None),  # 21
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
