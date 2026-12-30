"""Miniature camera lens, 7 elements, 5.31 mm, f/1.99. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-88.2698, 0.0096452, 0.0084842, -0.0073186, 0.0048511, -0.002425, 0.0008088, -0.00017018, 2.0263e-05, -1.0347e-06),
    2: (-99.0, 0.01938, 0.015772, -0.023513, 0.025085, -0.01778, 0.0080685, -0.002263, 0.00035436, -2.3533e-05),
    3: (0.3291, -0.022751, 0.02621, -0.043095, 0.050654, -0.040373, 0.020808, -0.0065831, 0.0011377, -7.7021e-05),
    4: (3.1803, -0.031664, 0.0084116, -0.0061857, 0.0065401, -0.0071679, 0.0055525, -0.0023914, 0.0004797, -1.8235e-05),
    5: (-99.0, -0.017576, -0.0067068, 0.0069548, -0.012446, 0.012709, -0.0083064, 0.0034222, -0.000829, 9.5163e-05),
    6: (0.2852, -0.017481, -0.012124, 0.019217, -0.027584, 0.024722, -0.01408, 0.0049223, -0.00096675, 8.1688e-05),
    7: (0.0365, 0.0043814, -0.035164, 0.028693, -0.0071867, -0.0038324, 0.0045716, -0.0018682, 0.00035531, -2.5836e-05),
    8: (0.502, 0.10663, -0.18532, 0.14045, -0.070143, 0.0245, -0.0057793, 0.0008671, -7.4987e-05, 2.9078e-06),
    9: (-95.2998, 0.14707, -0.16849, 0.12105, -0.061632, 0.021583, -0.005049, 0.0007506, -6.4031e-05, 2.3823e-06),
    10: (34.3725, -0.069484, 0.064131, -0.028722, 0.0063305, -0.00051972, -6.2941e-05, 1.8632e-05, -1.5991e-06, 4.7751e-08),
    11: (-4.789, 0.016936, -0.014269, 0.00075337, 0.0014586, -0.00061109, 0.00011785, -1.2467e-05, 7.0065e-07, -1.6396e-08),
    12: (-0.4202, 0.046531, -0.045823, 0.016784, -0.0037691, 0.00054256, -5.0096e-05, 2.8673e-06, -9.2469e-08, 1.2819e-09),
    13: (-0.9623, -0.093897, 0.0096134, -0.00017507, -5.1848e-05, 6.2891e-06, -3.9494e-07, 1.5648e-08, -3.6951e-10, 3.9361e-12),
    14: (-0.9972, -0.10007, 0.020126, -0.0029121, 0.00029079, -1.9684e-05, 8.8033e-07, -2.4789e-08, 3.9681e-10, -2.7479e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-7.5075, 0.3, 1.68),  # 1
    (-9.0034, 0.03, None),
    (2.9641, 0.5535, 1.55),
    (5.6102, 0.4989, None),
    (65.5921, 0.85, 1.55),  # 5
    (-4.268, 1.1194, None),
    (-2.0029, 0.3, 1.68),
    (-3.8541, 0.03, None),
    (-16.4549, 0.7107, 1.55),
    (-17.6746, 0.03, None),  # 10
    (2.301, 0.4961, 1.67),
    (4.0061, 0.8295, None),
    (2.2289, 0.7661, 1.54),
    (1.5281, 0.8862, None),
    (0.0, 0.21, 1.52),  # 15
    (0.0, 0.2769, None),  # 16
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
