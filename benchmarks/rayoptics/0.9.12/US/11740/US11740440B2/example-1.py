"""Miniature camera lens, 7 elements, 4.75 mm, f/1.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.82765, 0.011347, 0.009823, -0.0137, 0.014829, -0.00895, 0.00277, -0.00032, -3.4e-05, 0.0),
    3: (-28.9884, -0.04024, 0.035692, 0.022922, -0.09447, 0.107839, -0.06454, 0.020211, -0.00261, 0.0),
    4: (2.051852, -0.08995, 0.107103, -0.04344, -0.04222, 0.078781, -0.05385, 0.018487, -0.00258, 0.0),
    5: (-1.62878, -0.05184, 0.054827, 0.045928, -0.18087, 0.230994, -0.15137, 0.050274, -0.00615, 0.0),
    6: (0.0, -0.04558, 0.007406, -0.05942, 0.138064, -0.20373, 0.166104, -0.07072, 0.012499, 0.0),
    7: (0.0, -0.07237, -0.00049, 0.063973, -0.15828, 0.185024, -0.12747, 0.047855, -0.00741, 0.0),
    8: (-7.50001, -0.16338, 0.019482, 0.0891, -0.20179, 0.251654, -0.18675, 0.072234, -0.01103, 0.0),
    9: (-43.3425, -0.13969, 0.053322, -0.04409, 0.046303, -0.02601, 0.005008, 0.000495, -0.00017, 0.0),
    10: (-35.8472, -0.04914, 0.079451, -0.12508, 0.104596, -0.04839, 0.012091, -0.00149, 6.93e-05, 0.0),
    11: (-1.50001, 0.04626, -0.04661, 0.025667, -0.01096, 0.004046, -0.00093, 0.000107, -4.8e-06, 0.0),
    12: (7.571482, 0.087201, -0.13335, 0.090564, -0.03912, 0.010086, -0.00147, 0.000112, -3.5e-06, 0.0),
    13: (5.105203, 0.089544, -0.1134, 0.059939, -0.01987, 0.004299, -0.00058, 4.26e-05, -1.3e-06, 0.0),
    14: (-2.67053, -0.03831, -0.05335, 0.040182, -0.01152, 0.001781, -0.00016, 7.56e-06, -1.5e-07, 0.0),
    15: (-1.23141, -0.12374, 0.041768, -0.01029, 0.002055, -0.00033, 3.77e-05, -2.8e-06, 1.14e-07, -2e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (2.0162, 0.855, 1.545),
    (10.6777, 0.0985, None),
    (7.8452, 0.23, 1.678),
    (3.9716, 0.3878, None),  # 5
    (23.9301, 0.4937, 1.545),
    (235.6627, 0.2218, None),
    (19.6028, 0.295, 1.667),
    (11.1858, 0.3527, None),
    (-8.0892, 0.5458, 1.545),  # 10
    (-1.9589, 0.03, None),
    (-121.1201, 0.5907, 1.545),
    (-9.0649, 0.4014, None),
    (-4.4666, 0.43, 1.545),
    (2.4404, 0.1276, None),  # 15
    (0.0, 0.11, 1.519),
    (0.0, 0.7128, None),  # 17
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
