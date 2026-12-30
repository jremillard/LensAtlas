"""Projection lens, 31 elements, 5.702 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 50
EPD = 0.29  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, 4.387e-06, -2.3855e-09, 1.2418e-12, -2.2387e-16, 0.0),
    38: (0.0, 1.8717e-05, -2.9859e-08, 4.1374e-11, -4.0688e-14, 1.7008e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (82.295, 6.268, 1.834),  # 1
    (50.997, 10.444, None),
    (67.807, 4.696, 1.91082),
    (40.695, 15.206, None),
    (706.256, 6.16, 1.80835),  # 5
    (78.641, 1.058, None),
    (64.144, 3.53, 1.91082),
    (34.787, 15.994, None),
    (208.994, 2.64, 1.80518),
    (34.055, 19.36, None),  # 10
    (-28.05, 3.29, 1.84666),
    (-194.354, 8.072, None),
    (-62.553, 9.28, 1.91082),
    (-45.28, 1.07, None),
    (-321.404, 13.265, 1.80518),  # 15
    (-58.48, 0.2, None),
    (126.248, 6.87, 1.7859),
    (0.0, 70.0, None),
    (266.334, 2.02, 1.8061),
    (43.222, 2.747, None),  # 20
    (49.574, 10.21, 1.437),
    (-62.286, 0.606, None),
    (37.939, 8.83, 1.437),
    (0.0, 2.001, None),
    (70.37, 2.2, 1.834),  # 25
    (28.957, 13.459, None),
    (152.602, 5.82, 1.437),
    (-110.593, 0.3, None),
    (77.298, 13.77, 1.437),
    (-42.111, 0.389, None),  # 30
    (-77.298, 3.07, 1.8061),
    (384.91, 2.0, None),
    (32.68, 14.215, 1.437),
    (-74.31, 0.72, None),
    (-119.291, 2.415, 1.834),  # 35
    (28.527, 11.259, None),
    (200.231, 8.68, 1.80835),
    (-43.913, 2.0, None),
    (58.461, 6.46, 1.834),
    (0.0, 13.847, None),  # 40
    (0.0, 21.725, None),
    (-31.355, 5.61, 1.5168),
    (-25.637, 12.399, None),
    (-22.107, 2.461, 1.76182),
    (0.0, 8.007, None),  # 45
    (-39.411, 7.132, 1.80518),
    (-27.737, 7.997, None),
    (0.0, 9.908, 1.713),
    (-46.737, 64.697, None),
    (0.0, 5.604, None),  # 50
    (58.399, 5.387, 1.437),
    (-38.828, 2.748, None),
    (-30.365, 1.304, 1.8061),
    (64.151, 0.543, None),
    (27.287, 9.031, 1.437),  # 55
    (-38.242, 2.0, None),
    (98.826, 4.393, 1.437),
    (-58.829, 6.84, None),
    (-19.414, 1.954, 1.54814),
    (54.188, 4.373, None),  # 60
    (0.0, 7.217, 1.437),
    (-29.354, 4.073, None),
    (659.544, 6.666, 1.80518),
    (-46.816, 19.0, None),
    (0.0, 26.0, 1.5168),  # 65
    (0.0, 4.0, None),
    (0.0, 3.0, 1.48749),
    (0.0, 1.5, None),  # 68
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
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
print(json.dumps(out))
