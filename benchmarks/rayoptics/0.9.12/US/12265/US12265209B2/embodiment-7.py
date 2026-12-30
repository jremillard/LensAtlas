"""Microscope built into a smartphone, 3x, embodiment 7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.046  # no value depends on it
DISTANCE = 0.0877  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-21.4, 1.87, -5.05, 11.2, -16.3, 18.5, -12.6, 0.0),
    4: (-2.03, 2.26, -9.62, 6.67, 38.1, -112.0, 95.9, 0.0),
    5: (-3.57, 2.3, -10.6, 33.6, -94.9, 13.7, 50.1, 0.0),
    6: (0.307, 0.547, -2.73, 11.3, -11.5, -376.0, -19.4, 0.0),
    7: (2.99, 1.44, -3.11, -35.9, 70.2, 612.0, -7110.0, 0.0),
    8: (8.25, 2.77, 4.13, -257.0, 983.0, 37200.0, -512000.0, 0.0),
    9: (-2.3, -1.45, -55.7, 539.0, -6350.0, 5130.0, -19700.0, 0.0),
    10: (-30.0, -0.529, -42.9, 435.0, 1810.0, -40100.0, -4940.0, 0.0),
    11: (-30.0, -0.286, -6.08, 34.2, 2290.0, 20900.0, -464000.0, 0.0),
    12: (0.0861, 0.236, 1.17, 47.9, -174.0, -1480.0, 47800.0, 0.0),
    14: (-0.337, 0.00614, 0.00904, -0.0216, 0.0227, -0.0281, 0.00664, -0.0066),
    15: (0.0, -0.0053, -0.0406, 0.0214, -0.0485, 0.0045, -0.00259, 0.00888),
    16: (0.0, -0.0174, -0.0177, 0.0222, -0.0367, -0.0322, 0.0715, -0.0185),
    17: (-1.95, 0.0143, 0.0101, 0.06, -0.113, 0.0813, 0.0176, -0.0175),
    18: (12.8, -0.0743, -0.00688, 0.0588, -0.105, 0.0502, -0.00933, 0.0159),
    19: (-29.4, -0.363, 0.411, -0.296, 0.15, -0.0473, -0.00906, 0.0108),
    20: (-6.57, -0.322, 0.302, -0.0173, -0.0657, -0.0157, 0.035, -0.00988),
    21: (-3.74, -0.15, 0.102, -0.0139, 0.00237, -0.00286, 0.000757, -5.47e-05),
    22: (-14.1, -0.146, 0.0438, -0.00363, -0.000438, 0.000103, -6.37e-06, 1.16e-07),
    23: (-5.52, -0.0782, 0.0238, -0.0055, 0.000672, -1.31e-05, -6.9e-06, 5.82e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0375, 1.52),  # 1
    (0.0, 0.15, None),
    (-0.84034, 0.125, 1.54),
    (0.93458, 0.168, None),
    (0.43103, 0.223, 1.54),  # 5
    (0.93458, 0.113, None),
    (1.3405, 0.123, 1.63),
    (1.9493, 0.13, None),
    (-0.78125, 0.075, 1.63),
    (19.455, 0.025, None),  # 10
    (3.2154, 0.248, 1.54),
    (-0.46729, 0.0877, None),
    (0.0, 0.2, None),
    (1.6863, 0.403, 1.54),
    (165.84, 0.077, None),  # 15
    (7.6923, 0.23, 1.64),
    (2.7174, 0.409, None),
    (-7.9365, 0.58, 1.54),
    (-1.9531, 0.254, None),
    (-0.90909, 0.494, 1.64),  # 20
    (-1.443, 0.052, None),
    (1.6667, 0.842, 1.54),
    (1.4793, 0.5, None),
    (0.0, 0.3, 1.517),
    (0.0, 1.05, None),  # 25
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
