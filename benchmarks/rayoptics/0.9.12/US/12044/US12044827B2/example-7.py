"""Miniature camera lens, 6 elements, 6.1 mm, f/2.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-3.966, 0.058414, -0.023698, 0.024563, -0.019601, 0.0062625, 0.0035297, -0.0041889, 0.0015335, -0.00020789),
    2: (42.8068, -0.17231, 0.52407, -0.81647, 0.83686, -0.60736, 0.32371, -0.12191, 0.028161, -0.0028924),
    3: (-99.0, -0.1485, 0.3844, -0.55106, 0.39755, -0.10243, -0.034856, 0.028058, -0.0057211, 0.00030897),
    4: (-99.0, 0.084835, -0.12288, 0.064147, -0.34399, 0.85332, -0.90164, 0.48415, -0.13148, 0.014431),
    6: (-87.6238, 0.23165, -0.05374, -0.56825, 1.2128, -1.2501, 0.90563, -0.50549, 0.18306, -0.029515),
    7: (-35.635, 0.39119, -0.86681, 1.4203, -1.9709, 2.3369, -1.9954, 1.0941, -0.34634, 0.047256),
    8: (9.4202, 0.2449, -1.1014, 2.6859, -5.2481, 7.8148, -7.9545, 5.0962, -1.843, 0.28525),
    9: (18.8818, 0.080591, -0.43461, 0.77621, -0.50079, -0.85534, 2.6611, -3.0896, 1.7561, -0.40236),
    10: (-99.0, -0.015024, -0.050672, -0.075807, 0.31222, -0.64927, 0.76047, -0.50141, 0.17353, -0.024318),
    11: (-1.8889, -0.11252, 0.12542, -0.10527, 0.0057252, 0.0533, -0.044298, 0.017301, -0.0034849, 0.00029206),
    12: (-1.9289, -0.16462, 0.12482, -0.038486, -0.016772, 0.02156, -0.0094665, 0.0022159, -0.00027649, 1.4487e-05),
    13: (-38.0175, -0.073899, 0.02432, -0.0002555, -0.0042683, 0.0021644, -0.00050414, 5.8444e-05, -3.033e-06, 4.0624e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.9784, 0.9415, 1.55),  # 1
    (-66.6667, 0.03, None),
    (9.0153, 0.33, 1.68),
    (10.2452, 0.1271, None),
    (0.0, 0.0547, None),  # 5
    (-3.5987, 0.3786, 1.55),
    (-3.5016, 0.218, None),
    (-15.0473, 0.279, 1.68),
    (4.9628, 0.9177, None),
    (-34.0954, 0.3938, 1.55),  # 10
    (3.6697, 0.2199, None),
    (3.3385, 0.7492, 1.68),
    (4.6874, 0.4525, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.6845, None),  # 15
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
