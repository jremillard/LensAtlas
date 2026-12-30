"""Miniature camera lens, 7 elements, 4.005 mm, f/1.583. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    1: (-3.5658, -0.0001, 0.005, -0.035, 0.006, 0.0273, -0.0256, 0.0093, -0.0013),
    2: (-8.9286, -0.0626, -0.0074, 0.0197, 0.0322, -0.0484, 0.0209, -0.0032, 0.0),
    3: (-2.4366, -0.1197, 0.1825, -0.2203, 0.3179, -0.276, 0.1215, -0.0196, -0.0013),
    4: (100.0, -0.0946, 0.2806, -0.6992, 1.2789, -1.5482, 1.1736, -0.498, 0.0885),
    5: (0.0, -0.1422, 0.4096, -0.8391, 1.3535, -1.5621, 1.1838, -0.5146, 0.0955),
    6: (4.6754, -0.0927, 0.2136, -0.3628, 0.4139, -0.3014, 0.0714, 0.0601, -0.0365),
    7: (0.0, -0.1209, 0.1626, -0.5427, 1.1077, -1.5662, 1.4226, -0.7711, 0.1921),
    8: (0.0, -0.2042, 0.3103, -0.6247, 0.8383, -0.7972, 0.512, -0.2051, 0.0399),
    9: (-18.968, -0.0716, -0.0174, 0.0884, -0.0994, 0.0393, 0.0033, -0.0076, 0.0017),
    10: (-15.615, -0.0773, -0.0117, 0.074, -0.0868, 0.0537, -0.0194, 0.0038, -0.0003),
    11: (0.0, -0.0084, -0.0364, 0.0262, -0.0257, 0.0153, -0.0048, 0.0008, -5e-05),
    12: (-1.1609, 0.1575, -0.1551, 0.1106, -0.0597, 0.0227, -0.0054, 0.0007, -4e-05),
    13: (-4.7786, -0.1291, -0.0057, 0.0509, -0.0242, 0.0056, -0.0007, 5e-05, -1e-06),
    14: (-8.9618, -0.1202, 0.0579, -0.0202, 0.005, -0.0009, 0.0001, -7e-06, 2e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.9921, 0.289, 1.546),  # 1
    (1.7264, 0.046, None),
    (1.5033, 0.6884, 1.546),
    (25.0492, 0.0505, None),
    (6.5899, 0.2023, 1.679),  # 5
    (2.6775, 0.3951, None),
    (402.2288, 0.3033, 1.646),
    (26.2678, 0.2376, None),
    (2.0206, 0.2299, 1.646),
    (2.0389, 0.336, None),  # 10
    (8.9553, 0.5747, 1.546),
    (-1.6709, 0.338, None),
    (-3.8176, 0.331, 1.546),
    (1.6975, 0.1461, None),
    (0.0, 0.11, 1.519),  # 15
    (0.0, 0.59, None),  # 16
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
