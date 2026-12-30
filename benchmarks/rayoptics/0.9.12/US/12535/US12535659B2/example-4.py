"""Miniature camera lens, 7 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.082  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26, A28, A30
    1: (-98.9996, 0.028203, -0.015019, 0.0056609, -0.00029733, -0.00088954, 0.00052273, -0.00016327, 3.3286e-05, -4.6811e-06, 4.5942e-07, -3.0989e-08, 1.3717e-09, -3.5916e-11, 4.2188e-13),
    2: (-0.0031, 0.087092, -0.52421, 2.311, -6.5286, 12.331, -16.189, 15.187, -10.335, 5.1164, -1.8247, 0.45659, -0.076032, 0.0075608, -0.00033943),
    3: (1.987, 0.063891, -0.055482, 0.36125, -1.5772, 4.9207, -10.62, 15.95, -16.867, 12.624, -6.6449, 2.4033, -0.5679, 0.078842, -0.0048693),
    4: (11.1553, 0.17467, -0.21488, -0.48669, 22.89, -193.36, 903.82, -2727.4, 5609.5, -8004.2, 7879.4, -5196.8, 2152.6, -488.17, 42.333),
    5: (24.6809, 0.070937, -2.2403, 30.945, -297.96, 2001.9, -9674.2, 34201.0, -89052.0, 170320.0, -236060.0, 230450.0, -150110.0, 58525.0, -10325.0),
    6: (-63.5713, 0.0056673, -0.75926, 10.37, -129.91, 1217.3, -8386.8, 42264.0, -155270.0, 413210.0, -785520.0, 1037400.0, -902790.0, 464910.0, -107230.0),
    7: (2.3106, 0.079908, -0.61284, 16.12, -283.05, 3206.6, -24658.0, 132870.0, -510330.0, 1402400.0, -2731500.0, 3672100.0, -3229800.0, 1665700.0, -379890.0),
    8: (-18.4515, -0.35619, -2.8312, 54.227, -504.13, 3079.5, -13159.0, 40363.0, -89861.0, 145190.0, -168250.0, 136020.0, -72718.0, 23063.0, -3280.1),
    9: (-37.719, 0.054562, -2.0679, 14.973, -85.59, 402.25, -1532.3, 4574.2, -10392.0, 17543.0, -21477.0, 18437.0, -10491.0, 3546.9, -538.56),
    10: (-8.9754, -0.075954, -0.1976, 1.3051, -4.4304, 9.6339, -12.552, 5.5881, 11.733, -27.047, 28.162, -17.639, 6.8037, -1.4963, 0.14412),
    11: (-1.5312, 0.055671, -0.1345, 0.60162, -1.8601, 3.7233, -5.0811, 4.8884, -3.3654, 1.659, -0.57793, 0.13797, -0.021284, 0.0018872, -7.1601e-05),
    12: (-4.0134, -0.079804, -0.1898, 1.0873, -2.5354, 3.7711, -3.9556, 3.0496, -1.7526, 0.74819, -0.23312, 0.051282, -0.0075162, 0.00065655, -2.5795e-05),
    13: (-0.2381, -0.097563, -0.10867, 0.27426, -0.32504, 0.24294, -0.12262, 0.043282, -0.010884, 0.0019603, -0.00025097, 2.2291e-05, -1.3056e-06, 4.5333e-08, -7.0676e-10),
    14: (-5.3341, -0.038509, -0.0082059, 0.0052672, 0.014563, -0.018898, 0.010887, -0.0037807, 0.00086748, -0.00013633, 1.4789e-05, -1.0906e-06, 5.2251e-08, -1.4676e-09, 1.8349e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (163.1366, 0.5292, 1.54),  # 1
    (1.7816, 0.8207, None),
    (3.1547, 0.6798, 1.67),
    (4.4116, 0.4464, None),
    (-1017501.6386, 0.3086, 1.54),  # 5
    (-8.0888, 0.1611, None),
    (4.0174, 0.8549, 1.54),
    (-1.4207, 0.048, None),
    (5.8157, 0.2627, 1.67),
    (2.3014, 0.7433, None),  # 10
    (-4.0633, 0.7705, 1.54),
    (-0.8451, 0.0568, None),
    (2.7348, 0.5161, 1.64),
    (0.8575, 0.6112, None),
    (0.0, 0.21, 1.52),  # 15
    (0.0, 0.0403, None),  # 16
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
