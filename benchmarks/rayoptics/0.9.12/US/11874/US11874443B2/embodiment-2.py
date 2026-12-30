"""Miniature camera lens, 7 elements, 5.484 mm, f/1.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.65184, 0.0010451, 0.041235, -0.089033, 0.11872, -0.099114, 0.05256, -0.017227, 0.003186, -0.0002544),
    2: (68.279, 0.14315, -0.42159, 0.83289, -1.098, 0.95488, -0.5391, 0.18985, -0.037858, 0.0032607),
    3: (22.083, 0.12794, -0.36852, 0.69856, -0.87924, 0.71614, -0.36379, 0.10737, -0.015546, 0.00062278),
    4: (4.1856, -0.02346, 0.1714, -0.61781, 1.2253, -1.4832, 1.1216, -0.51736, 0.1335, -0.014879),
    5: (99.9, -0.056457, 0.15466, -0.50203, 1.0166, -1.3159, 1.0806, -0.54235, 0.15181, -0.018137),
    6: (84.231, -0.046962, 0.04656, -0.11485, 0.19891, -0.22551, 0.16153, -0.069008, 0.016138, -0.0016009),
    7: (-37.664, -0.043041, 0.030602, -0.07604, 0.11829, -0.11312, 0.065017, -0.02141, 0.0037229, -0.00026597),
    8: (92.829, -0.048501, 0.030447, -0.037933, 0.023167, -0.0051601, -0.0023022, 0.0017896, -0.00041108, 3.2203e-05),
    9: (-60.096, -0.017947, -0.068296, 0.10817, -0.088389, 0.044014, -0.014008, 0.0027404, -0.00029554, 1.3327e-05),
    10: (-26.029, -0.039976, -0.027879, 0.039043, -0.020903, 0.0062696, -0.0011336, 0.00012352, -7.5266e-06, 1.9798e-07),
    11: (-1.0473, 0.0029395, -0.008091, -0.0042628, 0.00381, -0.001356, 0.00026531, -2.914e-05, 1.685e-06, -4.006e-08),
    12: (-10.678, 0.062388, -0.011365, -0.0077425, 0.0046468, -0.0012299, 0.00018698, -1.6563e-05, 7.9161e-07, -1.5756e-08),
    13: (-37.903, -0.049459, 0.0092294, -0.00030263, -9.5695e-05, 1.5094e-05, -1.0609e-06, 4.1068e-08, -8.4366e-10, 7.1211e-12),
    14: (-8.7021, -0.044996, 0.012326, -0.0029589, 0.00053287, -6.3261e-05, 4.6929e-06, -2.0856e-07, 5.0787e-09, -5.2141e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.157, 0.794, 1.5935),  # 1
    (14.676, 0.04, None),
    (7.05, 0.313, 1.67),
    (3.081, 0.53, None),
    (38.337, 0.259, 1.67),  # 5
    (35.781, 0.236, None),
    (12.093, 0.422, 1.5444),
    (19.333, 0.441, None),
    (5.026, 0.302, 1.5661),
    (3.643, 0.399, None),  # 10
    (4.412, 0.726, 1.5346),
    (-5.382, 0.425, None),
    (-8.666, 0.515, 1.5346),
    (2.708, 0.586, None),
    (0.0, 0.11, 1.5168),  # 15
    (0.0, 0.277, None),  # 16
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
