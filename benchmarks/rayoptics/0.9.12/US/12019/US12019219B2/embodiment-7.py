"""Wide-angle lens, 9 elements, 5.2 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-9.1784, 0.019076, -0.012176, 0.0050709, -0.0043737, 0.0019752, -0.00039907),
    3: (-83.5018, 0.0095297, -0.03064, 0.022784, -0.008792, 0.0020836, -0.00039452),
    4: (-25.0944, -0.0048242, -0.011013, 0.015208, -0.0046169, 0.0010419, -0.00022539),
    5: (9.3106, 0.0025149, -0.020444, 0.017127, -0.011136, 0.0055144, -0.00099479),
    6: (-20.9827, -0.023336, 0.0029828, -0.011593, 0.008199, -0.0013358, -8.4485e-05),
    7: (-7.4108, -0.021626, 0.015937, -0.014584, 0.0095822, -0.0028419, 0.0002925),
    8: (-12.5036, -0.0092227, 0.0046954, -0.0028298, 0.0012618, -0.00032017, 2.9378e-05),
    9: (90.0, -0.014809, -0.0004767, -2.9553e-05, -0.00046809, 0.00021261, -3.5951e-05),
    10: (-47.9399, -0.013095, -0.0056905, 0.0056626, -0.0031191, 0.00071671, -5.8124e-05),
    11: (71.7529, -0.049976, 0.02323, -0.012839, 0.0038678, -0.00065741, 5.1789e-05),
    12: (-0.8615, 0.044098, -0.019209, 0.00204, 0.00072216, -0.00025826, 2.3699e-05),
    13: (-0.7921, 0.033136, -0.026236, 0.01072, -0.0025506, 0.00031488, -1.4999e-05),
    14: (-0.9685, -0.031408, 0.0040648, -0.00081829, 9.9921e-05, -1.3268e-05, 5.5195e-07),
    15: (-35.6938, 0.018306, -0.012451, 0.0030326, -0.00046173, 3.923e-05, -1.3642e-06),
    16: (0.7499, -0.0029995, 7.0327e-05, 8.822e-05, -1.7207e-05, 1.4457e-06, -4.19e-08),
    17: (-8.7909, 0.0058861, -0.00072011, 0.00049486, -0.0001401, 1.3223e-05, -4.0963e-07),
    18: (38.8735, -0.034732, -0.0022156, 0.0014578, -0.0001905, 1.1918e-05, -3.089e-07),
    19: (-6.1704, -0.019514, 0.0024287, -0.00017635, 7.4729e-06, -1.7533e-07, 1.748e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.2, None),  # 1
    (3.4158, 0.3514, 1.54),
    (6.8894, 0.1, None),
    (10.7758, 0.2725, 1.54),
    (21.8763, 0.0785, None),  # 5
    (7.2891, 0.2, 1.64),
    (4.8564, 0.2523, None),
    (9.3127, 0.7638, 1.54),
    (-288.2087, 0.4332, None),
    (12.7877, 0.6284, 1.54),  # 10
    (-22.5933, 0.1, None),
    (-2.9667, 0.2, 1.64),
    (-5.4132, 0.1977, None),
    (2.4617, 0.5354, 1.54),
    (6.8061, 0.6491, None),  # 15
    (-6.034, 0.2804, 1.54),
    (-2.8892, 0.7894, None),
    (-23.9379, 0.35, 1.54),
    (2.0457, 0.3978, None),
    (0.0, 0.2, 1.52),  # 20
    (0.0, 0.3, None),  # 21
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
