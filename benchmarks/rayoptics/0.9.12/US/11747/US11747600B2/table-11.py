"""Miniature camera lens, 5 elements, 3.7375 mm, f/0.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (3.860456, -0.00754909, 0.003907, -0.002169167, 0.0006848064, -0.0001215338, 1.174107e-05, -4.797204e-07),
    2: (-67.41883, -0.0008038252, 0.0009724105, 0.0008740952, -0.0006349056, 0.0001812762, -2.342057e-05, 1.119576e-06),
    4: (2.143984, -0.06189103, 0.05407646, -0.04810557, 0.03097083, -0.01214271, 0.002492343, -0.0002075099),
    5: (-0.2688272, -0.1035005, 0.03691991, -0.01556006, 0.003277084, -0.0004090561, 7.7615e-05, -1.206673e-05),
    6: (-7.753847, -0.008835968, -0.02408256, 0.0247677, -0.02304949, 0.01062859, -0.002245366, 0.0001760683),
    7: (-15.74199, 0.03435062, -0.0009770166, -0.001154149, -0.002854454, 0.001200497, -0.0001755367, 9.053857e-06),
    8: (-2.779203, 0.07156201, -0.03430538, 0.02931102, -0.01654238, 0.004383475, -0.0005372325, 2.502191e-05),
    9: (-1.265437, 0.0394829, -0.03057765, 0.01745063, -0.006595221, 0.001508809, -0.0001864643, 9.954648e-06),
    10: (-2.5887, -0.01979829, 0.01606013, -0.009004992, 0.002150697, -0.0002517956, 1.413413e-05, -2.945607e-07),
    11: (-5.943835, -0.002376332, 0.01307309, -0.008089183, 0.001886571, -0.0002191968, 1.27656e-05, -2.986422e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (6.639990197, 1.132, 1.661),  # 1
    (-8.404194369, 0.292, None),
    (0.0, 0.026, None),
    (5.582903484, 0.276, 1.584),
    (2.474329642, 0.397, None),  # 5
    (5.630788647, 0.96, 1.661),
    (-19.74554188, 0.226, None),
    (-2.958448239, 1.371, 1.661),
    (-2.036680821, 0.05, None),
    (2.621058282, 0.9, 1.661),  # 10
    (2.022023734, 0.719, None),
    (0.0, 0.215, 1.517),
    (0.0, 0.6488, None),  # 13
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
