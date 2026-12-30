"""Miniature camera lens, 7 elements, 3.937 mm, f/2.13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-10.675, -0.081348, -0.0049425, 0.033314, -0.025937, -0.0024695, 0.0037474, 0.0037747),
    2: (-4.5634, -0.073041, -0.021009, 0.030361, 0.0035036, -0.0076829, -0.002863, 0.0026039),
    3: (0.070203, -0.15133, 0.065119, 0.0048652, -0.0051678, 0.0090685, -0.0019423, -0.0025723),
    4: (-766.19, -0.076891, 0.043911, 0.0073413, 0.0073202, -0.012576, -0.003806, 0.005375),
    5: (17.843, -0.025781, -0.0011569, -0.0017737, -0.0046708, -0.0041102, -0.0027997, -0.0025102),
    6: (0.0, -0.023483, 0.029647, -0.012545, -0.0047531, -0.0036828, -0.002339, 0.0011132),
    7: (0.27073, -0.11724, 0.031481, -0.012904, 0.0056516, -0.0024724, 0.00051622, -0.00065151),
    8: (0.13794, -0.08882, -0.0010322, 0.0013535, 0.0030991, -0.00061489, -0.001165, 1.2088e-05),
    9: (5.0579, 0.017483, 0.021771, -0.0052671, -0.0003152, 6.7323e-05, 6.2059e-05, -1.0721e-05),
    10: (-4.6938, -0.032531, 0.034568, -0.0041405, -0.00065404, 3.9371e-06, -8.7197e-06, 3.5125e-06),
    11: (75.091, -0.017645, 0.0026635, 0.00022518, 1.3997e-05, -3.3722e-05, 3.4502e-06, -1.0052e-07),
    12: (-0.98827, -0.0154, -0.0028571, 0.00015915, -2.0456e-05, 3.2446e-06, -9.7227e-07, 1.3585e-07),
    13: (-10.98, -0.035408, -0.0010212, 0.00022269, -1.0249e-06, -2.5395e-06, 3.0164e-07, 5.9608e-08),
    14: (-4.5589, -0.036781, 0.005604, -0.00033407, -3.4972e-07, 8.5257e-07, -2.2264e-08, -5.891e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.741, 0.24, 1.6355),  # 1
    (1.372, 0.04, None),
    (1.794, 0.488, 1.5352),
    (19.718, 0.253, None),
    (8.48, 0.347, 1.5352),  # 5
    (-12.965, 0.085, None),
    (1.986, 0.273, 1.6613),
    (2.158, 1.296, None),
    (-3.991, 0.481, 1.8014),
    (-1.576, 0.03, None),  # 10
    (21.414, 0.656, 1.8208),
    (10.929, 0.08, None),
    (4.434, 0.31, 1.6613),
    (1.32, 0.565, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.5, None),  # 16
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
