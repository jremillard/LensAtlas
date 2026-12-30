"""Ultra wide-angle camera lens, 8 elements, 1.36 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.069  # no value depends on it
DISTANCE = 4750.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26, A28, A30
    3: (8.2487, -0.024211, 0.050252, -0.059057, 0.049973, -0.030256, 0.013223, -0.0042181, 0.00098791, -0.00016951, 2.1039e-05, -1.8368e-06, 1.0692e-07, -3.7231e-09, 5.8631e-11),
    4: (-0.1717, -0.14831, 0.94853, -5.3778, 19.578, -47.592, 79.956, -95.079, 81.124, -49.805, 21.799, -6.6324, 1.3323, -0.15882, 0.0085043),
    5: (1.6382, -0.014839, 0.27449, -1.8908, 7.8802, -21.345, 39.33, -50.721, 46.55, -30.552, 14.23, -4.5914, 0.97559, -0.12277, 0.0069296),
    6: (55.2207, 0.10859, -0.94767, 8.2905, -44.727, 160.79, -401.36, 713.69, -916.15, 850.91, -566.27, 263.15, -81.07, 14.874, -1.2299),
    8: (-65.8328, 0.012733, -0.094588, 0.30322, -0.51061, 0.30032, 0.47651, -1.2213, 1.2736, -0.76831, 0.27812, -0.056267, 0.004906, 0.0, 0.0),
    9: (0.1181, -0.024923, 0.088028, -0.21408, 0.34821, -0.37615, 0.27387, -0.13476, 0.044088, -0.0091678, 0.0010942, -5.6933e-05, 0.0, 0.0, 0.0),
    10: (0.6009, -0.023218, 0.049214, -0.097535, 0.13547, -0.13054, 0.089624, -0.044545, 0.016101, -0.0042041, 0.00077725, -9.7817e-05, 7.7853e-06, -3.3755e-07, 5.3948e-09),
    11: (-0.0342, -0.036133, -0.080611, 0.36486, -0.61972, 0.54282, -0.22427, -0.014517, 0.069591, -0.040629, 0.013106, -0.0026489, 0.00033504, -2.4392e-05, 7.8351e-07),
    12: (-1.0163, 0.033061, 0.101, -0.055083, -0.11388, 0.13545, 0.0054053, -0.10476, 0.092896, -0.043757, 0.012946, -0.0024906, 0.00030429, -2.1546e-05, 6.7552e-07),
    13: (99.9, -0.007854, 0.12887, -0.20726, 0.20015, -0.1216, 0.038183, 0.0042254, -0.010946, 0.0058194, -0.0017805, 0.00034726, -4.2745e-05, 3.0388e-06, -9.5342e-08),
    14: (0.2044, -0.0055177, -0.10108, 0.18121, -0.21013, 0.17968, -0.11503, 0.054887, -0.019266, 0.0048799, -0.00086606, 0.00010252, -7.3801e-06, 2.6232e-07, -2.0857e-09),
    15: (-6.8177, 0.12009, -0.45536, 0.78084, -0.91718, 0.78769, -0.50269, 0.23965, -0.08527, 0.022474, -0.0043144, 0.00058495, -5.2961e-05, 2.8682e-06, -7.0165e-08),
    16: (-1.3249, 0.054664, -0.27678, 0.41408, -0.40248, 0.27451, -0.13485, 0.048394, -0.012759, 0.0024634, -0.00034357, 3.3635e-05, -2.1891e-06, 8.4924e-08, -1.4839e-09),
    17: (-0.2557, 0.053236, -0.087062, 0.074872, -0.061154, 0.043466, -0.023557, 0.0092943, -0.0026456, 0.00054112, -7.8648e-05, 7.9158e-06, -5.2393e-07, 2.0493e-08, -3.586e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (8.3946, 0.494, 1.62),  # 1
    (2.8771, 2.0195, None),
    (-15.4392, 0.2907, 1.54),
    (1.5771, 0.1374, None),
    (2.8117, 0.6605, 1.67),  # 5
    (9.4329, 0.8875, None),
    (0.0, 0.135, None),
    (-21.7683, 1.3167, 1.54),
    (-2.2178, 0.1024, None),
    (4.5882, 1.744, 1.69),  # 10
    (-5.9856, 0.1048, None),
    (-1.8262, 0.2676, 1.67),
    (93.3034, 0.0428, None),
    (3.2466, 1.0384, 1.54),
    (-12.8683, 0.0442, None),  # 15
    (1.4963, 0.9391, 1.54),
    (2.85, 0.7005, None),
    (0.0, 0.1995, 1.52),
    (0.0, 0.4655, None),  # 19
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
