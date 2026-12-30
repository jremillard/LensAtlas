"""Miniature camera lens, 7 elements, 4.0052 mm, f/1.58. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    1: (-1.7971, 0.02, 0.0153, -0.0575, 0.0794, -0.0689, 0.0296, -0.0048, 0.0),
    2: (0.0, -0.0249, -0.1102, 0.1727, -0.1632, 0.1101, -0.0441, 0.0076, 0.0),
    3: (0.0, 0.0215, -0.1293, 0.2068, -0.2278, 0.2, -0.1022, 0.0204, 0.0),
    4: (72.117, -0.0714, 0.2664, -0.6184, 0.7522, -0.5313, 0.203, -0.0324, 0.0),
    5: (-15.337, -0.2046, 0.4728, -0.8108, 0.9542, -0.6926, 0.2852, -0.0496, 0.0),
    6: (-5.3786, -0.102, 0.2031, -0.1151, -0.1096, 0.3352, -0.285, 0.0916, 0.0),
    7: (0.0, -0.0443, -0.0061, -0.1088, 0.0952, -0.0067, -0.0694, 0.0382, 0.0),
    8: (0.0, -0.1919, 0.079, 0.0071, -0.1552, 0.1775, -0.0954, 0.0212, 0.0),
    9: (-54.709, -0.2046, -0.0908, 0.3474, -0.3213, 0.1526, -0.0388, 0.0033, 0.0),
    10: (0.0, -0.1486, -0.156, 0.3054, -0.2298, 0.1087, -0.0342, 0.0052, 0.0),
    11: (0.0, 0.0817, -0.1186, -0.0496, 0.1291, -0.0835, 0.0241, -0.0026, 0.0),
    12: (-1.7559, 0.2122, -0.171, 0.0184, 0.0388, -0.0196, 0.0037, -0.0003, 0.0),
    13: (-4.6993, 0.0063, -0.2121, 0.1837, -0.071, 0.0154, -0.0019, 0.0001, -4e-06),
    14: (-1.1263, -0.2142, 0.0916, -0.0298, 0.0072, -0.0012, 0.0001, -9e-06, 3e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.8221, 0.5822, 1.544),  # 1
    (4.8276, 0.0564, None),
    (4.5461, 0.3826, 1.544),
    (15.5127, 0.03, None),
    (3.9113, 0.2, 1.661),  # 5
    (2.2301, 0.3911, None),
    (14.8039, 0.351, 1.544),
    (6.0045, 0.0516, None),
    (4.0426, 0.2943, 1.639),
    (6.0069, 0.3029, None),  # 10
    (50.3009, 0.5717, 1.544),
    (-1.4551, 0.3562, None),
    (-3.9227, 0.34, 1.544),
    (1.8149, 0.18, None),
    (0.0, 0.21, 1.518),  # 15
    (0.0, 0.62, None),  # 16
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
