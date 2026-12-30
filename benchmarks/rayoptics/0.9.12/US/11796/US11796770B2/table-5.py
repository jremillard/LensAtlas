"""Miniature camera lens, 6 elements, 9 mm, f/2.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.45  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.26877, 0.0017443, -0.001033, 0.00034578, 5.3116e-06, -1.7599e-05, -1.5436e-06, 6.5501e-07, 2.2067e-07, -5e-08),
    2: (-120.23, 0.010961, -0.00083615, -0.00021321, 3.8858e-05, 7.9423e-06, 8.1454e-07, -4.8837e-07, -1.8228e-07, 2.5557e-08),
    3: (-16.358, 0.0032072, 0.0010362, -0.00023071, -6.9444e-05, 7.4123e-05, 1.5197e-05, -4.0521e-06, -2.3889e-06, 4.345e-07),
    4: (-4.1521, 0.019616, 0.0040322, 0.0013946, 0.000323, 0.00021444, 0.00011007, 1.7212e-05, -1.7973e-05, -1.9038e-05),
    5: (-1000.0, 0.031004, 0.019084, 0.00034925, 0.00010133, -0.00047232, -3.6456e-05, 0.0001823, 9.6844e-05, -7.8701e-05),
    6: (0.0081992, 0.041738, -0.005016, -0.001526, -6.8866e-05, 0.00010804, 0.00032786, 0.00022841, -0.00017383, 0.0),
    7: (-13.32, -0.071341, 0.010877, 0.0040283, -0.00071666, -0.00073217, -4.4195e-05, 0.00011757, 6.3716e-05, -2.982e-05),
    8: (-9.112, -0.052356, 0.007978, 0.002118, -0.0007045, -0.00015168, 1.9639e-05, 1.4921e-05, 8.1802e-07, -1.2739e-06),
    9: (29.389, -0.0055752, 0.00063477, -0.00042555, 6.7588e-05, -6.3921e-06, 3.5324e-08, 4.6402e-08, 2.017e-10, -1.545e-10),
    10: (0.64682, -0.0034273, 0.00041625, -0.00012192, -2.3119e-07, 2.8454e-06, -4.9688e-07, 4.2605e-08, -2.1707e-09, 9.4888e-11),
    11: (-2.3347, -0.0025719, -0.0016766, 0.00082913, -0.00013277, 1.1658e-05, -6.201e-07, 2.051e-08, -3.798e-10, 2.327e-12),
    12: (-6.079, -0.010963, -0.00077933, 0.00048353, -7.7208e-05, 6.5129e-06, -3.3148e-07, 1.0284e-08, -1.3999e-10, 6.374e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.701, 1.396, 1.5444),  # 1
    (-7.754, 0.211, None),
    (5.184, 0.451, 1.64),
    (1.732, 0.335, None),
    (64.033, 0.532, 1.5444),  # 5
    (-27.831, 0.374, None),
    (2.222, 0.249, 1.5444),
    (1.944, 2.409, None),
    (-21.369, 0.866, 1.64),
    (-5.674, 0.617, None),  # 10
    (-2.227, 0.981, 1.5346),
    (-2.773, 0.086, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.524, None),  # 14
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
