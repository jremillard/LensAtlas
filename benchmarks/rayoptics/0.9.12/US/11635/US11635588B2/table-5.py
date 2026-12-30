"""Camera lens, 6 elements, 4.65 mm, f/1.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.0027, -0.0011719, 0.011665, -0.036435, 0.068719, -0.073038, 0.040152, -0.0081965, -0.0014001, 0.00043007),
    3: (0.0, -0.035348, 0.0082635, -0.074041, 0.25126, -0.49108, 0.5865, -0.42283, 0.1682, -0.028296),
    4: (99.0, -0.052828, 0.075454, -0.23794, 0.84626, -1.7519, 2.2052, -1.6653, 0.69527, -0.1229),
    5: (5.5504, -0.012961, 0.046725, 0.097096, -0.60115, 2.0126, -3.8036, 4.1709, -2.477, 0.62695),
    6: (-1.3607, -0.042843, -0.080115, 0.39833, -1.683, 4.146, -6.4022, 6.0384, -3.1834, 0.72269),
    7: (-45.9001, -0.037852, -0.1007, 0.45628, -1.3805, 2.4612, -2.8026, 1.9726, -0.77903, 0.13344),
    8: (99.0, -0.090837, -0.10491, 0.33548, -0.50114, 0.36536, -0.013858, -0.2042, 0.15076, -0.036033),
    9: (99.0, -0.065753, -0.10927, 0.25063, -0.28639, 0.20554, -0.079554, 0.010681, 0.0018548, -0.00052506),
    10: (45.752, 0.0571, -0.13119, 0.07888, -0.013363, -0.024156, 0.023149, -0.0093448, 0.0018354, -0.00014228),
    11: (99.0, 0.10596, -0.14137, 0.092608, -0.042747, 0.013658, -0.0028841, 0.00037993, -2.8167e-05, 8.9675e-07),
    12: (-0.66, -0.11883, 0.010795, 0.0068045, -0.0029002, 0.00062685, -8.6768e-05, 7.5497e-06, -3.7043e-07, 7.7448e-09),
    13: (-0.9817, -0.1844, 0.091226, -0.042533, 0.013972, -0.0029862, 0.00040436, -3.3369e-05, 1.5307e-06, -2.9943e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.5842, None),  # 1
    (1.6003, 0.8244, 1.55),
    (5.1734, 0.126, None),
    (21.6322, 0.25, 1.67),
    (6.0057, 0.2268, None),  # 5
    (8.8343, 0.2864, 1.55),
    (8.5941, 0.1873, None),
    (20.2799, 0.2929, 1.65),
    (500.0, 0.5567, None),
    (21.9294, 0.6832, 1.67),  # 10
    (41.4545, 0.123, None),
    (3.4267, 0.6888, 1.64),
    (1.8221, 0.4263, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.421, None),  # 15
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
