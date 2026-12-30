"""Wide-angle lens, 6 elements, 2.751 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    3: (-2.33652, 0.012737, -0.011042, 0.0055287, -0.001379, 0.00013435, 3.2058e-05, -1.5016e-05, 2.2968e-06, -1.3191e-07),
    4: (-102.794, 0.044226, -0.085765, 0.09115, -0.063991, 0.031153, -0.010235, 0.0021595, -0.00026543, 1.4449e-05),
    5: (-3.90441, 0.052856, -0.082926, 0.093047, -0.071573, 0.038158, -0.013622, 0.0031074, -0.00040819, 2.3452e-05),
    6: (-15.226, 0.012309, -0.0050366, 0.0046889, -0.0048056, 0.0044969, -0.0026065, 0.0009286, -0.00018464, 1.5992e-05),
    7: (-10.4482, 0.019601, -0.0032521, -0.003097, 0.0055907, -0.0054554, 0.0025607, -0.00055473, 3.4939e-05, -2.8161e-07),
    8: (-4.35385, -0.12606, 0.17782, -0.17952, 0.12057, -0.054552, 0.016127, -0.0029322, 0.00028931, -1.1536e-05),
    9: (0.406046, -0.16491, 0.23091, -0.2244, 0.1561, -0.075072, 0.024237, -0.0049849, 0.00058907, -3.0559e-05),
    10: (92.0392, -0.075169, 0.070541, -0.048649, 0.026988, -0.010579, 0.0028106, -0.00048064, 4.7596e-05, -2.078e-06),
    11: (-6.00462, -0.014001, 0.0029792, -0.00091053, 0.00020577, -3.0295e-05, 2.8236e-06, -1.6148e-07, 5.1672e-09, -7.0021e-11),
    12: (-69.3324, -0.015094, 0.0033439, -0.0011209, 0.00023562, -3.0408e-05, 2.4343e-06, -1.1857e-07, 3.2037e-09, -3.6901e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (54.09, 0.865, 1.6936),  # 1
    (2.768, 2.106, None),
    (-2.006, 0.637, 1.5444),
    (-5.676, 0.09, None),
    (5.497, 0.861, 2.0655),  # 5
    (-7.248, 1.37, None),
    (6.46, 1.699, 1.5444),
    (-2.383, 0.14, None),
    (-3.114, 0.839, 1.67),
    (23.89, 1.699, None),  # 10
    (4.16, 1.677, 1.5444),
    (17.223, 0.215, None),
    (0.0, 0.3, 1.5168),
    (0.0, 0.108, None),  # 14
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
