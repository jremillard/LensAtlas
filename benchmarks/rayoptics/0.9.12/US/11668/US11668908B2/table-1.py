"""Miniature camera lens, 6 elements, 5.41 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-2.4565, 0.037097, -0.00085, 0.000104, 0.001381, -0.00171, 0.001414, -0.00078, 0.000249, -3.7e-05),
    2: (-7.607, -0.05216, 0.082185, -0.09342, 0.082094, -0.05193, 0.021961, -0.00584, 0.000926, -8.1e-05),
    3: (-20.1005, -0.04721, 0.075134, -0.07701, 0.061754, -0.03167, 0.007994, 0.000569, -0.00076, 0.000112),
    4: (-5.9963, 0.006271, 0.021105, -0.02444, 0.011588, 0.058936, -0.13941, 0.14173, -0.07086, 0.014403),
    5: (-90.2531, -0.04025, -0.05508, 0.21681, -0.62691, 1.1069, -1.2281, 0.83137, -0.31377, 0.050819),
    6: (-42.8198, -0.08723, 0.036803, -0.02959, 0.011216, 0.000689, -0.01575, 0.01813, -0.00817, 0.001365),
    7: (-99.0, -0.13175, 0.06902, -0.03476, 0.033828, -0.04477, 0.029281, -0.00935, 0.001553, -0.00014),
    8: (-99.0, -0.10388, 0.044395, -0.01811, 0.018827, -0.02168, 0.013633, -0.00475, 0.000916, -7.7e-05),
    9: (-96.8031, -0.02094, -0.02465, 0.020819, -0.0144, 0.007972, -0.00306, 0.00071, -8.7e-05, 4.31e-06),
    10: (-4.4313, 0.002244, -0.0206, 0.009501, -0.00283, 0.000822, -0.00018, 2.26e-05, -1.4e-06, 3.26e-08),
    11: (0.0354, -0.08697, 0.028155, -0.00341, 0.000157, -1.6e-07, 6.38e-07, -1.4e-07, 8.58e-09, -1.8e-10),
    12: (-18.4131, -0.04329, 0.011532, -0.00211, 0.000308, -3.9e-05, 3.87e-06, -2.5e-07, 9.37e-09, -1.5e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.0455, 0.9091, 1.55),  # 1
    (10.816, 0.03, None),
    (8.6243, 0.435, 1.68),
    (4.1257, 0.4772, None),
    (-16.3294, 0.4019, 1.55),  # 5
    (-16.2577, 0.1618, None),
    (-85.7588, 0.35, 1.67),
    (103.8418, 0.5549, None),
    (12.4791, 0.6539, 1.55),
    (-4.2645, 0.9559, None),  # 10
    (-4.6621, 0.4872, 1.54),
    (3.1447, 0.4626, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.1302, None),  # 14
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
