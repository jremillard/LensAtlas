"""Miniature camera lens, 7 elements, 3.879 mm, f/2.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-5.2553, -0.047455, 0.029057, -0.049365, -0.02283, 0.066676, -0.031067, 0.0031526),
    2: (-4.7536, -0.016555, -0.035775, 0.019168, -0.0064961, -0.0081285, 0.026423, -0.014432),
    3: (-1.0658, -0.071646, 0.060031, -0.001857, -0.0016097, -0.0036747, -0.0054645, -6.2645e-05),
    4: (0.0, -0.026176, 0.04218, -0.019394, 0.0058279, -0.019038, -0.010881, 0.001485),
    5: (0.0, -0.010467, 0.013006, -0.0039848, -0.049677, 0.0057827, 0.0078063, -0.0034589),
    6: (15.098, -0.020331, -0.0006145, -0.019296, 0.0055252, 0.00059303, 0.004263, 0.0034873),
    7: (0.0, -0.13267, 0.010579, 0.0038238, 0.0094512, 0.0024318, 0.0097642, -0.011772),
    8: (0.0, -0.10742, 0.023031, 0.0024026, 0.0038363, 0.0024122, 0.0011228, -0.0019383),
    9: (6.0069, -0.0042537, 0.0077963, -0.005754, -0.00064669, 0.0010111, 0.0013673, -0.001199),
    10: (-3.9138, -0.060297, 0.030485, -0.0055268, -0.00064523, -8.2132e-05, 7.6108e-05, -2.5995e-05),
    11: (0.0, -0.01982, 0.002682, -0.00066585, -1.104e-05, -3.1089e-05, 1.3564e-05, -1.2458e-06),
    12: (-72.46, -0.0098583, -0.0040684, 0.0005536, -3.2128e-06, 9.5727e-07, -1.0533e-06, 3.0253e-07),
    13: (-9.2062, -0.038991, 0.0013349, 0.00038264, 2.4182e-05, 5.7302e-07, -6.1514e-07, -1.6864e-08),
    14: (-5.4665, -0.034755, 0.0050287, -0.00037538, 6.2019e-06, 5.5073e-07, -1.5047e-08, -1.0026e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.794, 0.205, 1.6713),  # 1
    (1.276, 0.042, None),
    (1.881, 0.5, 1.7725),
    (10.735, 0.099, None),
    (-45.331, 0.309, 1.5346),  # 5
    (-5.944, 0.498, None),
    (-27.521, 0.28, 1.6613),
    (15.058, 0.306, None),
    (-3.469, 0.974, 1.5352),
    (-0.86, 0.03, None),  # 10
    (-52.0, 0.361, 1.8014),
    (4.18, 0.03, None),
    (2.654, 0.3, 1.5352),
    (0.905, 0.536, None),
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
