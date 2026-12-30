"""Miniature camera lens, 6 elements, 4.64 mm, f/1.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-6.5426, 0.14433, -0.060432, -0.007797, 0.060485, -0.025029, -0.045968, 0.057711, -0.025194, 0.0038855),
    2: (3.6771, -0.074567, 0.10592, -0.22616, 0.5557, -0.92211, 0.91527, -0.52529, 0.16046, -0.020206),
    3: (75.1249, -0.13482, 0.25822, -0.44907, 0.99702, -1.7143, 1.8543, -1.1774, 0.4016, -0.05681),
    4: (2.0585, -0.076265, 0.13491, 0.20205, -1.3522, 3.4963, -5.2162, 4.6042, -2.2168, 0.44962),
    5: (98.181, -0.09263, 0.22316, -1.1547, 3.4716, -6.4494, 7.3705, -5.0234, 1.8601, -0.28453),
    6: (0.0, -0.14574, 0.03237, 0.27916, -1.0887, 1.9316, -2.0071, 1.2455, -0.4249, 0.060871),
    7: (0.0, -0.22358, 0.091186, 0.13439, -0.51628, 0.81612, -0.79324, 0.48198, -0.16352, 0.023117),
    8: (38.2781, -0.16488, 0.058948, 0.0031311, -0.027318, 0.018226, -0.0084527, 0.0053168, -0.002149, 0.00032275),
    9: (0.0, -0.022049, -0.054481, 0.063832, -0.082162, 0.07737, -0.046569, 0.016395, -0.0030044, 0.00021976),
    10: (-1.5468, 0.028315, -0.024422, 0.0093352, -0.0078624, 0.00729, -0.0030905, 0.00064658, -6.6592e-05, 2.7056e-06),
    11: (-0.9025, -0.19544, 0.14002, -0.087634, 0.040521, -0.011584, 0.0020074, -0.00020703, 1.1733e-05, -2.8194e-07),
    12: (-15.4867, -0.073426, 0.030994, -0.010016, 0.0020899, -0.00025688, 1.4465e-05, 2.1863e-07, -6.5195e-08, 2.1679e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.7506, 0.7481, 1.55),  # 1
    (7.1284, 0.0948, None),
    (13.5379, 0.23, 1.67),
    (4.2622, 0.3215, None),
    (14.7423, 0.5999, 1.55),  # 5
    (-800.0, 0.1324, None),
    (16.5917, 0.2747, 1.67),
    (19.4467, 0.3734, None),
    (-78.6069, 0.6226, 1.55),
    (-2.3813, 0.5289, None),  # 10
    (-5.523, 0.5142, 1.55),
    (2.0826, 0.619, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.2733, None),  # 14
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
