"""Miniature camera lens, 6 elements, 5.1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26, A28, A30
    1: (0.0, -0.0090058, 0.13857, -1.0217, 4.7516, -14.749, 31.797, -48.808, 54.041, -43.256, 24.788, -9.9124, 2.6263, -0.41427, 0.029448),
    2: (0.0, -0.03066, -0.16099, 1.7499, -9.8477, 35.741, -88.764, 155.8, -196.57, 179.06, -116.77, 53.175, -16.063, 2.8926, -0.23509),
    3: (0.0, -0.0675, 0.29353, -2.2046, 12.042, -43.751, 109.98, -196.46, 252.69, -234.39, 155.15, -71.367, 21.636, -3.8799, 0.31113),
    4: (0.0, -0.011842, -0.15932, 2.1233, -14.373, 64.574, -201.17, 444.88, -706.63, 807.13, -656.05, 369.63, -136.98, 29.979, -2.9305),
    5: (0.0, -0.070564, 0.39279, -4.0015, 25.055, -105.34, 309.19, -649.11, 986.83, -1088.1, 861.25, -476.8, 175.24, -38.406, 3.7988),
    6: (0.0, -0.052039, -0.081744, 0.53194, -2.5878, 8.2545, -18.249, 28.83, -33.057, 27.602, -16.618, 7.0246, -1.9766, 0.33209, -0.025166),
    7: (0.0, -0.080329, 0.1019, -0.76157, 3.3696, -9.688, 19.218, -27.136, 27.704, -20.51, 10.908, -4.0625, 1.0059, -0.14874, 0.009936),
    8: (0.0, -0.092254, -0.039432, 0.26163, -0.688, 1.3044, -1.7884, 1.7791, -1.2921, 0.68408, -0.26063, 0.069424, -0.012239, 0.00128, -6.0005e-05),
    9: (0.0, -0.072249, 0.014588, -0.15058, 0.74509, -1.8454, 2.923, -3.1804, 2.442, -1.3346, 0.5161, -0.13796, 0.024235, -0.0025158, 0.00011685),
    10: (0.0, -0.024102, 0.0062114, 0.019047, -0.029665, 0.030328, -0.021085, 0.010027, -0.0033684, 0.000819, -0.00014492, 1.8318e-05, -1.5708e-06, 8.1787e-08, -1.9455e-09),
    11: (0.0, -0.15262, 0.044138, 0.0066808, -0.012506, 0.0062708, -0.0018941, 0.00038847, -5.6409e-05, 5.8839e-06, -4.3934e-07, 2.2969e-08, -7.999e-10, 1.6692e-11, -1.5808e-13),
    12: (-1.0, -0.15, 0.065774, -0.023351, 0.0063124, -0.0012713, 0.00018749, -1.9839e-05, 1.4521e-06, -6.7341e-08, 1.4051e-09, 3.3887e-11, -3.1594e-12, 8.4312e-14, -8.387e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.0296, 0.7141, 1.54),  # 1
    (7.9137, 0.094, None),
    (15.6883, 0.3181, 1.67),
    (6.5144, 0.3541, None),
    (29.4266, 0.5664, 1.54),  # 5
    (-10.2749, 0.3683, None),
    (-4.5085, 0.4222, 1.62),
    (-10.0335, 0.1705, None),
    (-66.7769, 0.7959, 1.54),
    (-3.23, 0.5642, None),  # 10
    (9.7068, 0.8038, 1.54),
    (1.7651, 0.5781, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.3404, None),  # 14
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
