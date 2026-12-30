"""Wide-angle lens, 7 elements, 5.02 mm, f/1.99. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-84.4311, 0.0039842, 0.021668, -0.021948, 0.015922, -0.0081137, 0.0027064, -0.00056073, 6.5156e-05, -3.234e-06),
    2: (-99.0, 0.015274, 0.01911, -0.019459, 0.017006, -0.011029, 0.0046131, -0.0011706, 0.00015998, -8.595e-06),
    3: (1.3978, 0.03699, -0.11518, 0.17889, -0.19244, 0.14076, -0.068814, 0.021433, -0.0038287, 0.00029929),
    4: (0.0163, -0.051244, 0.012477, 0.019295, -0.0664, 0.096042, -0.080231, 0.039733, -0.010784, 0.0012416),
    6: (23.391, -0.016603, -0.0040201, 0.00056389, -0.0005733, -0.0019123, 0.00301, -0.0019493, 0.00060621, -7.1351e-05),
    7: (-2.067, -0.014153, -0.010278, 0.016228, -0.026335, 0.026071, -0.016427, 0.0063711, -0.001389, 0.00013103),
    8: (0.0196, 0.0079365, -0.030595, 0.01686, 0.0055535, -0.011365, 0.0067826, -0.0020592, 0.00031962, -1.9842e-05),
    9: (1.0136, 0.075543, -0.1319, 0.085313, -0.034285, 0.0095397, -0.0018549, 0.00025069, -2.2512e-05, 1.0544e-06),
    10: (33.5262, 0.099108, -0.10219, 0.061192, -0.026173, 0.0079931, -0.0016878, 0.00023146, -1.8412e-05, 6.4132e-07),
    11: (-0.768, -0.043624, 0.045745, -0.019945, 0.003588, 0.00018851, -0.00021426, 4.1153e-05, -3.505e-06, 1.1494e-07),
    12: (-4.1914, 0.023975, -0.016016, 2.7652e-05, 0.002003, -0.00075763, 0.00014138, -1.4913e-05, 8.4473e-07, -1.9873e-08),
    13: (-0.427, 0.059828, -0.050112, 0.017345, -0.0037258, 0.00052345, -4.821e-05, 2.7991e-06, -9.2536e-08, 1.3222e-09),
    14: (-0.9972, -0.087968, 0.004035, 0.0017379, -0.00037674, 3.7492e-05, -2.1814e-06, 7.6101e-08, -1.4806e-09, 1.2388e-11),
    15: (-0.9939, -0.11574, 0.021345, -0.0027138, 0.0002353, -1.3756e-05, 5.3192e-07, -1.3055e-08, 1.8486e-10, -1.1559e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-6.7168, 0.3201, 1.68),  # 1
    (-5.1737, 0.0553, None),
    (4.8046, 0.4886, 1.55),
    (4.5451, 0.2096, None),
    (0.0, 0.1897, None),  # 5
    (8.2214, 0.8198, 1.55),
    (-5.1919, 1.1391, None),
    (-2.0047, 0.3389, 1.68),
    (-4.3903, 0.03, None),
    (-19.8296, 0.781, 1.55),  # 10
    (-4.6043, 0.0748, None),
    (2.6397, 0.5871, 1.67),
    (4.1213, 0.9107, None),
    (1.8807, 0.5233, 1.54),
    (1.309, 0.8874, None),  # 15
    (0.0, 0.21, 1.52),
    (0.0, 0.3361, None),  # 17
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
