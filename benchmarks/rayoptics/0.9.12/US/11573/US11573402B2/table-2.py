"""Wide-angle lens, 6 elements, 4.53 mm, f/1.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-6.7405, 0.15522, -0.047105, -0.18509, 0.66389, -1.1105, 1.0951, -0.64508, 0.2098, -0.029079),
    2: (3.6872, -0.068433, 0.086444, -0.1596, 0.35599, -0.58246, 0.58613, -0.3442, 0.10809, -0.014127),
    3: (60.4033, -0.12256, 0.18918, -0.1794, 0.26216, -0.43496, 0.47141, -0.27428, 0.074357, -0.0062115),
    4: (0.9833, -0.070423, 0.11558, 0.23163, -1.4123, 3.792, -6.0218, 5.6996, -2.9454, 0.64037),
    5: (99.0, -0.086025, 0.093599, -0.48277, 1.3703, -2.538, 2.8853, -1.9075, 0.65603, -0.084955),
    6: (0.0, -0.15286, 0.15768, -0.21267, -0.03028, 0.52748, -0.95564, 0.87112, -0.39744, 0.071007),
    7: (0.0, -0.26407, 0.30478, -0.62388, 1.229, -1.7486, 1.4786, -0.66991, 0.14034, -0.0088766),
    8: (-88.4129, -0.19858, 0.15815, -0.25455, 0.43681, -0.54185, 0.41794, -0.18717, 0.044561, -0.0043459),
    9: (0.0, -0.0060778, -0.092504, 0.15977, -0.20995, 0.17203, -0.087415, 0.026536, -0.0043403, 0.00029176),
    10: (-1.4626, 0.040565, -0.041573, 0.044052, -0.043886, 0.027021, -0.0092639, 0.0017575, -0.00017346, 6.9567e-06),
    11: (-1.4031, -0.19059, 0.14259, -0.088984, 0.040508, -0.011504, 0.0019966, -0.00020743, 1.1894e-05, -2.9023e-07),
    12: (-17.6496, -0.074248, 0.032258, -0.010532, 0.0019888, -0.00014227, -1.8944e-05, 4.9598e-06, -3.9887e-07, 1.147e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.7201, 0.7401, 1.55),  # 1
    (7.0033, 0.1146, None),
    (12.8179, 0.23, 1.67),
    (4.2845, 0.3309, None),
    (23.5492, 0.4433, 1.55),  # 5
    (76.0601, 0.1263, None),
    (13.7448, 0.26, 1.67),
    (12.0728, 0.4032, None),
    (29.3723, 0.5245, 1.55),
    (-2.4897, 0.6469, None),  # 10
    (-5.0786, 0.4903, 1.54),
    (2.2596, 0.5931, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.2338, None),  # 14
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
