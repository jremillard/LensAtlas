"""Miniature camera lens, 5 elements, 3.44 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-1.0186, 0.051566, 0.014673, -0.065029, 0.42156, -1.0945, 1.3078, -0.62619),
    2: (-13.0, -0.21089, 0.49427, -0.36864, -1.053, 3.2824, -3.8551, 1.5968),
    3: (-10.3788, -0.26572, 0.64232, 0.019202, -3.1939, 7.6235, -7.9527, 3.1197),
    4: (-4.9256, -0.10261, 0.52598, -1.1788, 3.1901, -6.7419, 8.2526, -4.0086),
    5: (0.0, -0.2468, -0.079032, 0.62577, -3.024, 6.5838, -7.6867, 3.988),
    6: (-9.5449, -0.21478, -0.012928, -0.014057, -0.02784, 0.12481, -0.17252, 0.10281),
    7: (0.0, -0.0058109, -0.10065, 0.12926, -0.16472, 0.11209, -0.035401, 0.0040459),
    8: (-9.1914, -0.10388, 0.17424, -0.19435, 0.13988, -0.056196, 0.011527, -0.00095582),
    9: (-1.7572, -0.20415, 0.043518, 0.077462, -0.050767, 0.013294, -0.0016492, 7.9065e-05),
    10: (-9.8056, -0.151, 0.088276, -0.034184, 0.008169, -0.001193, 9.5133e-05, -2.8875e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.4082, 0.5652, 1.55),  # 1
    (9.0585, 0.0537, None),
    (10.2103, 0.242, 1.67),
    (3.0844, 0.3265, None),
    (-16.5544, 0.4843, 1.53),  # 5
    (-11.2906, 0.4116, None),
    (7.7012, 0.6448, 1.55),
    (-1.3207, 0.2505, None),
    (-3.2838, 0.34, 1.57),
    (1.3657, 0.4124, None),  # 10
    (0.0, 0.21, 1.52),
    (0.0, 0.2891, None),  # 12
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
