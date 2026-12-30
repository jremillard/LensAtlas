"""Miniature camera lens, 7 elements, 6.65 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.33  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.1773, -0.00219, 0.006525, -0.01543, 0.021193, -0.01801, 0.009481, -0.00302, 0.00053, -4e-05),
    3: (6.4146, -0.01506, 0.013442, -0.02505, 0.033774, -0.03443, 0.023416, -0.00984, 0.002301, -0.00023),
    4: (0.2247, -0.02315, 0.018774, -0.02529, 0.030707, -0.02938, 0.019654, -0.00823, 0.001926, -0.00019),
    5: (0.0042, -0.01206, 0.015283, -0.01665, 0.017959, -0.0159, 0.010621, 0.00467, 0.001184, -0.00013),
    6: (0.3047, 0.007344, -0.0036, 0.027397, -0.05149, 0.055861, -0.03678, 0.01459, -0.0032, 0.000298),
    7: (0.0, 0.002944, -0.01133, 0.04643, -0.09442, 0.11681, -0.08908, 0.041013, -0.01045, 0.001135),
    8: (85.9828, -0.0291, 0.018896, -0.05725, 0.09613, -0.10881, 0.078614, -0.03484, 0.008588, -0.0009),
    9: (-49.2757, -0.03681, 0.032739, -0.06058, 0.070497, -0.05447, 0.027082, -0.0083, 0.001426, -0.0001),
    10: (-6.2157, -0.04406, 0.021033, -0.01491, 0.009325, -0.00467, 0.001557, -0.00032, 3.64e-05, -1.7e-06),
    11: (-79.3799, -0.01334, -0.00606, 0.007013, -0.00351, 0.00101, -0.00018, 1.95e-05, -1.2e-06, 3.13e-08),
    12: (-42.0186, 0.012614, -0.01308, 0.004531, -0.00125, 0.000238, -3e-05, 2.36e-06, -1.1e-07, 2.08e-09),
    13: (3.5118, 0.020711, -0.00961, 0.001936, -0.00028, 2.77e-05, -1.2e-06, -2.2e-08, 4.09e-09, -1.1e-10),
    14: (-1.0927, -0.00685, 0.000133, 0.000586, -0.00011, 9.89e-06, -5.1e-07, 1.59e-08, -2.7e-10, 2.02e-12),
    15: (-45.4695, -0.01752, 0.003446, -0.00049, 5.26e-05, -4.4e-06, 2.57e-07, -9.4e-09, 1.9e-10, -1.7e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.7351, None),  # 1
    (2.3459, 0.7892, 1.55),
    (4.8563, 0.0745, None),
    (4.6785, 0.31, 1.67),
    (3.1812, 0.1401, None),  # 5
    (5.0958, 0.525, 1.55),
    (15.1225, 0.4421, None),
    (-24.5035, 0.4177, 1.67),
    (-23.2, 0.5518, None),
    (7.9164, 0.48, 1.65),  # 10
    (6.5447, 0.6743, None),
    (6.0667, 0.8004, 1.55),
    (-10.7022, 0.6437, None),
    (-3.1185, 0.63, 1.54),
    (7.5148, 0.2672, None),  # 15
    (0.0, 0.21, 1.52),
    (0.0, 0.5261, None),  # 17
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
