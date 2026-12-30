"""Wide-angle lens, 7 elements, 5.31 mm, f/1.99. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-94.8434, 0.012049, 0.0044195, -0.0038275, 0.0029082, -0.0016955, 0.0006295, -0.0001439, 1.8417e-05, -1.0064e-06),
    2: (-83.1308, 0.017724, 0.01762, -0.027267, 0.029024, -0.020353, 0.0091425, -0.0025468, 0.00039875, -2.6653e-05),
    3: (0.236, -0.027026, 0.035684, -0.057808, 0.066149, -0.051697, 0.0264, -0.0083964, 0.0014897, -0.00010708),
    4: (2.3261, -0.033063, 0.0063851, 0.00041109, -0.0057932, 0.0062073, -0.0032196, 0.0009491, -0.00017526, 3.2909e-05),
    6: (-20.5193, -0.017624, -0.0022752, -0.012047, 0.027231, -0.036562, 0.028973, -0.013403, 0.0033353, -0.00033559),
    7: (0.9926, -0.014441, -0.024515, 0.047033, -0.070838, 0.067239, -0.04071, 0.015225, -0.0032113, 0.00029295),
    8: (0.037, 0.010891, -0.024582, -0.010982, 0.049382, -0.050262, 0.027647, -0.0087228, 0.001476, -0.00010328),
    9: (0.6996, 0.072771, -0.12806, 0.082285, -0.030487, 0.0065445, -0.00052738, -8.3303e-05, 2.1719e-05, -1.3127e-06),
    10: (99.0, 0.096125, -0.099371, 0.059667, -0.025431, 0.0076993, -0.00161, 0.00021922, -1.7415e-05, 6.106e-07),
    11: (1.0092, -0.016861, 0.02484, -0.01268, 0.0023858, 0.00017365, -0.00016439, 3.0934e-05, -2.5867e-06, 8.3232e-08),
    12: (-4.0064, 0.018318, -0.016947, 0.0043775, -0.00077993, 0.00012613, -1.9037e-05, 1.9823e-06, -1.1073e-07, 2.4635e-09),
    13: (-0.3759, 0.034531, -0.027887, 0.0081456, -0.0014478, 0.00016658, -1.256e-05, 6.0279e-07, -1.6706e-08, 2.0278e-10),
    14: (-0.9389, -0.085865, 0.0045897, 0.0013269, -0.00029288, 2.9022e-05, -1.695e-06, 5.983e-08, -1.1842e-09, 1.0128e-11),
    15: (-0.9993, -0.10189, 0.018888, -0.0025282, 0.00022928, -1.368e-05, 5.2274e-07, -1.2111e-08, 1.5033e-10, -7.1859e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-8.3079, 0.3, 1.68),  # 1
    (-9.1969, 0.03, None),
    (2.9075, 0.5484, 1.55),
    (5.045, 0.1765, None),
    (0.0, 0.3173, None),  # 5
    (32.3358, 0.6921, 1.55),
    (-5.2323, 1.0313, None),
    (-1.9883, 0.3, 1.68),
    (-4.2858, 0.03, None),
    (-74.023, 0.8485, 1.55),  # 10
    (-5.8711, 0.0318, None),
    (2.8389, 0.7009, 1.67),
    (4.6343, 0.9614, None),
    (2.3897, 0.6096, 1.54),
    (1.5086, 0.8862, None),  # 15
    (0.0, 0.21, 1.52),
    (0.0, 0.2297, None),  # 17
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
