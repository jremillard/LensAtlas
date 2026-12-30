"""Miniature camera lens, 6 elements, 5.37 mm, f/1.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-2.4857, 0.036186, 0.001134, -0.00521, 0.009338, -0.0089, 0.005348, -0.00203, 0.00045, -4.8e-05),
    2: (7.6622, -0.04012, 0.054867, -0.04244, 0.008442, 0.024822, -0.03254, 0.018913, -0.0055, 0.00064),
    3: (-13.3184, -0.0408, 0.057078, -0.04008, 0.007114, 0.025595, -0.03319, 0.019736, -0.00591, 0.000715),
    4: (-6.3394, 0.004678, 0.021839, -0.0199, 0.005729, 0.051019, -0.11304, 0.11403, -0.05739, 0.011849),
    5: (-99.0, -0.04678, -0.02008, 0.089096, -0.3091, 0.59567, -0.70354, 0.50003, -0.1964, 0.033042),
    6: (11.4009, -0.10944, 0.069001, -0.05392, 0.015875, 0.014987, -0.03431, 0.02876, -0.0111, 0.00167),
    7: (-94.6814, -0.13777, 0.068645, -0.02033, 0.009678, -0.02262, 0.01711, -0.00571, 0.00114, -0.00015),
    8: (-81.2533, -0.09084, 0.020487, 0.01718, -0.02052, 0.008516, -0.00208, 0.000488, -8.1e-05, 4.28e-06),
    9: (50.0, -0.01607, -0.02401, 0.019272, -0.01485, 0.009339, -0.0039, 0.000954, -0.00012, 6.24e-06),
    10: (-4.5534, 0.001048, -0.0163, 0.006771, -0.00217, 0.000858, -0.00024, 3.51e-05, -2.6e-06, 7.63e-08),
    11: (-0.0324, -0.06564, 0.014735, 0.000651, -0.00062, 0.0001, -8.1e-06, 3.53e-07, -7.6e-09, 5.33e-11),
    12: (-12.0881, -0.03981, 0.010354, -0.00202, 0.000319, -4.1e-05, 3.86e-06, -2.4e-07, 8.26e-09, -1.2e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.0647, 0.8786, 1.55),  # 1
    (12.1753, 0.0449, None),
    (8.8632, 0.4153, 1.68),
    (3.9868, 0.4862, None),
    (-15.4027, 0.3847, 1.55),  # 5
    (-28.2691, 0.142, None),
    (11.6651, 0.33, 1.67),
    (14.2972, 0.5993, None),
    (50.1499, 0.706, 1.55),
    (-3.319, 0.9453, None),  # 10
    (-5.1327, 0.4929, 1.54),
    (3.0824, 0.4788, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.1464, None),  # 14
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
