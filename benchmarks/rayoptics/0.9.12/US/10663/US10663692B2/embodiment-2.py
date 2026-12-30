"""Miniature camera lens, 6 elements, 4.352 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.4789, -0.010882437, 0.006828088, -0.011199013, 0.013360725, -0.009989409, 0.003094609, -0.000377439),
    2: (0.72659, -0.013793188, -0.00065445, 0.005978188, -0.000370239, -0.012221541, 0.008138772, -0.00183425),
    3: (-6.0471, 0.004701751, -0.026145143, 0.00265031, 0.037970122, -0.069240527, 0.033315777, -0.003751665),
    4: (15.511, -0.051417413, -0.028120083, -0.03607144, 0.060788154, -0.067114171, 0.027235836, -0.001807414),
    5: (-747430.0, -0.06148411, -0.021004019, -0.050378346, -0.007876449, 0.024958662, 0.002923706, -0.002612063),
    6: (-3904000.0, -0.036864731, 0.044262658, -0.14138368, 0.1510262, -0.086816799, 0.021491903, 0.000387608),
    7: (3.3831, -0.016988972, 0.050014693, 0.072974214, -0.059539213, -0.012666417, 0.020910913, -0.003463592),
    8: (-0.51774, 0.004086046, -0.038502387, 0.060093349, -0.037425037, 0.01778235, -0.003014074, -9.6871e-06),
    9: (-7.3444, 0.018350339, -0.19393182, 0.36239786, -0.43042071, 0.30184068, -0.11179691, 0.01666673),
    10: (-0.019041, -0.15169212, 0.23840051, -0.2568233, 0.17106128, -0.063874961, 0.0123, -0.000966),
    11: (-14.402, -0.15169212, 0.030895892, -0.002140374, -0.000272881, 1.12e-05, 7.58e-06, -6.72e-07),
    12: (-4.943, -0.10590706, 0.016444854, -0.002992222, 0.000319944, -1.73e-05, 4.44e-07, -1.15e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.887, 0.348, 2.0964),  # 1
    (2.198, 0.284, None),
    (2.951, 0.412, 1.514),
    (5.377, 0.284, None),
    (-243.134, 0.241, 2.0945),  # 5
    (-241.474, 0.205, None),
    (-2.826, 0.592, 1.53),
    (-1.519, 0.052, None),
    (-1.872, 0.268, 1.614),
    (-5.309, 0.232, None),  # 10
    (1.83, 0.961, 1.5081),
    (1.895771, 0.715, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.697, None),  # 14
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
