"""Miniature camera lens, 8 elements, 9.026 mm, f/1.93. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.45  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.0083053, -0.0057548, 0.012302, -0.013367, 0.0087405, -0.0035757, 0.00092406, -0.00014661, 1.3047e-05, -5.0002e-07),
    2: (-1.2971, -0.0126, 0.0031416, 0.0060972, -0.006417, 0.0031366, -0.00090613, 0.00015783, -1.5336e-05, 6.3647e-07),
    3: (6.1047, -0.016869, 0.0079182, 0.003747, -0.0060469, 0.0034421, -0.0011183, 0.00021716, -2.3352e-05, 1.0628e-06),
    4: (-13.534, -0.0010371, 0.016299, -0.021569, 0.021488, -0.014347, 0.0061771, -0.0016412, 0.00024481, -1.5654e-05),
    5: (0.0, -0.0104, 0.00095062, -0.0032289, 0.0085299, -0.0085902, 0.0045734, -0.0013727, 0.00022149, -1.4959e-05),
    6: (220.35, -0.025125, 0.012019, -0.018993, 0.024901, -0.019208, 0.0088079, -0.0023864, 0.00035545, -2.2462e-05),
    7: (300.97, -0.010746, -0.013909, 0.012767, -0.0035467, -0.0026572, 0.0025435, -0.00091266, 0.00016072, -1.1536e-05),
    8: (-673.6, 0.0028383, -0.028373, 0.038486, -0.033109, 0.018163, -0.0064536, 0.0014196, -0.00017399, 9.0207e-06),
    9: (0.0, 0.01254, -0.040383, 0.037026, -0.023464, 0.010695, -0.0034259, 0.00070365, -8.0891e-05, 3.9051e-06),
    10: (97.397, 0.0088233, -0.023036, 0.012554, -0.0038558, 0.00063647, -4.5313e-05, -1.0266e-06, 3.9879e-07, -2.1074e-08),
    11: (6.3258, 0.029072, -0.01896, 0.0049455, -0.00049613, -0.00021969, 0.00010532, -2.0517e-05, 1.9801e-06, -7.5953e-08),
    12: (9.7634, 0.0035013, -0.0072323, 0.0017785, -0.00014572, -4.8105e-05, 1.7139e-05, -2.2274e-06, 1.3369e-07, -3.0965e-09),
    13: (-6.46, -0.0022164, -0.0026647, 0.00021966, 1.6399e-05, -3.7553e-06, 2.7398e-07, -1.0415e-08, 2.0828e-10, -1.7399e-12),
    14: (-20.909, 0.014651, -0.0068841, 0.0011844, -0.00012542, 8.7398e-06, -3.9281e-07, 1.0733e-08, -1.589e-10, 9.546e-13),
    15: (-22.921, -0.025988, 0.0044789, -0.00046249, 3.2517e-05, -1.536e-06, 4.7092e-08, -8.8893e-10, 9.3155e-12, -4.1197e-14),
    16: (-14.928, -0.012884, 0.00098947, -2.2163e-06, -8.0874e-06, 8.308e-07, -4.1544e-08, 1.1472e-09, -1.6667e-11, 9.9371e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.979, 1.345, 1.545),  # 1
    (13.451, 0.039, None),
    (11.794, 0.3, 1.67),
    (6.043, 0.526, None),
    (-83.564, 0.412, 1.6037),  # 5
    (-534.209, 0.14, None),
    (50.676, 0.47, 1.5975),
    (-22.223, 0.338, None),
    (-13.841, 0.353, 1.67),
    (-44.53, 0.714, None),  # 10
    (-8.14, 0.5, 1.6011),
    (-11.424, 0.307, None),
    (3.309, 0.55, 1.5571),
    (5.298, 1.76, None),
    (-5.512, 0.837, 1.5352),  # 15
    (14.818, 0.431, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.484, None),  # 18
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
