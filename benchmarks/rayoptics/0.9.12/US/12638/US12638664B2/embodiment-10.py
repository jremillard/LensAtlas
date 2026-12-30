"""Microscope built into a smartphone, 1.6x, embodiment 10. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.072  # no value depends on it
DISTANCE = 0.388  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-18.2, 0.0762, -0.0216, 0.00592, 0.000151, -0.00011, -2.71e-05, 3.49e-07),
    4: (-3.71, 0.0062, -0.00626, -0.000918, -0.000499, 6.23e-05, 7.48e-05, -1.4e-05),
    5: (-25.8, -0.126, 0.174, -0.0292, -0.0189, 0.00647, 0.0, 0.0),
    6: (-13.2, 0.232, -0.108, 0.138, -0.0169, -0.0211, 0.0, 0.0),
    7: (-1.8, 0.0268, -0.0593, 0.0536, 0.00371, -0.0111, 0.0, 0.0),
    8: (0.724, -0.532, 0.686, -0.638, 0.25, 0.0739, -0.101, 0.0),
    9: (0.0, 0.0981, 0.203, 0.0238, -0.573, 0.456, -0.235, -0.000163),
    10: (0.0, 0.231, 0.122, -0.0296, -0.521, 0.345, -6.68e-10, -7.32e-11),
    11: (0.0, 0.0245, 0.0571, -0.129, 0.118, 0.175, 3.73e-10, -4.59e-11),
    12: (41.8, -0.143, 0.0962, -0.175, 0.489, -0.663, 0.452, 0.000606),
    13: (-3.68, -0.00203, -0.00721, -0.188, 0.33, -0.207, -0.0133, 4.38e-06),
    14: (-13.4, 0.0226, 0.0774, -0.159, 0.0386, 0.0751, -0.0175, -3.77e-05),
    15: (0.0, -0.0979, 0.0667, 0.0285, -0.0586, -0.0177, 0.0546, 0.0),
    16: (-0.261, -0.00771, 0.00215, 0.0254, 0.0159, -0.0692, 0.0532, 0.0),
    18: (0.0861, -0.00369, -0.00114, -0.00292, 0.000664, 0.000353, -0.000712, 0.0),
    19: (-30.0, 0.00447, 0.00594, -0.00209, -0.00874, -0.00498, 0.00691, 0.0),
    20: (-30.0, 0.00827, 0.0419, -0.0266, -0.0069, 0.00956, 7.35e-05, 0.0),
    21: (-2.3, 0.0227, 0.0544, -0.0329, 0.0242, -0.00122, 0.000294, 0.0),
    22: (8.25, -0.0432, -0.00403, 0.0157, -0.00375, -0.00888, 0.00763, 0.0),
    23: (2.99, -0.0226, 0.00304, 0.00219, -0.000268, -0.000146, 0.000106, 0.0),
    24: (0.307, -0.00854, 0.00267, -0.000687, 4.38e-05, 8.97e-05, 2.9e-07, 0.0),
    25: (-3.57, -0.0359, 0.0103, -0.00205, 0.000362, -3.27e-06, -7.47e-07, 0.0),
    26: (-2.03, -0.0354, 0.0094, -0.000407, -0.000145, 2.68e-05, -1.43e-06, 0.0),
    27: (-21.4, -0.0292, 0.00493, -0.000684, 6.24e-05, -4.4e-06, 1.88e-07, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.225, 1.52),  # 1
    (0.0, 0.15, None),
    (-1.45, 0.375, 1.53),
    (2.08, 0.0795, None),
    (1.71, 0.452, 1.53),  # 5
    (-2.46, 0.0188, None),
    (1.84, 0.231, 1.64),
    (1.29, 0.359, None),
    (-209.0, 0.225, 1.53),
    (-5.36, 0.03, None),  # 10
    (11.1, 0.366, 1.53),
    (-8.62, 0.228, None),
    (-0.953, 0.21, 1.64),
    (-1.75, 0.033, None),
    (6.29, 0.53, 1.53),  # 15
    (-1.59, 0.388, None),
    (0.0, 0.25, None),
    (1.87, 0.99, 1.54),
    (-12.9, 0.1, None),
    (-77.8, 0.3, 1.63),  # 20
    (3.13, 0.52, None),
    (-7.8, 0.49, 1.63),
    (-5.36, 0.45, None),
    (-3.73, 0.89, 1.54),
    (-1.73, 0.67, None),  # 25
    (-3.74, 0.5, 1.54),
    (3.35, 0.6, None),
    (0.0, 0.15, 1.52),
    (0.0, 0.227, None),  # 29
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
