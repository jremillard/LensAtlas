"""Camera lens, 6 elements, 4.58 mm, f/1.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.0081, -0.006839, 0.044165, -0.1318, 0.23539, -0.24437, 0.13693, -0.030898, -0.0035311, 0.0018341),
    3: (0.0, -0.035325, 0.032959, -0.21053, 0.67321, -1.2742, 1.4737, -1.0261, 0.39461, -0.06431),
    4: (87.7022, -0.056147, 0.090454, -0.32716, 1.2115, -2.593, 3.3472, -2.577, 1.092, -0.19531),
    5: (4.4979, -0.01214, 0.0072404, 0.32214, -1.3103, 3.4634, -5.7319, 5.7832, -3.2537, 0.79428),
    6: (23.1275, -0.027573, -0.26586, 1.4565, -5.3383, 12.01, -17.025, 14.812, -7.241, 1.5306),
    7: (-93.1433, -0.069801, 0.093246, -0.33473, 0.61622, -0.79009, 0.59858, -0.21586, 0.0016446, 0.016544),
    8: (99.0, -0.10333, 0.011898, -0.063224, 0.45826, -1.0856, 1.3304, -0.92492, 0.34572, -0.054563),
    9: (99.0, -0.058911, -0.15748, 0.41682, -0.5881, 0.55243, -0.32494, 0.11232, -0.020748, 0.0015731),
    10: (8.7211, 0.069212, -0.12918, 0.024705, 0.075373, -0.094579, 0.054841, -0.017415, 0.0028988, -0.00019738),
    11: (24.492, 0.10572, -0.13292, 0.071676, -0.023914, 0.0046845, -0.0003862, -2.7858e-05, 7.9572e-06, -4.4033e-07),
    12: (-0.7535, -0.12164, 0.013091, 0.0049207, -0.0019515, 0.00035461, -4.1242e-05, 3.1422e-06, -1.415e-07, 2.8139e-09),
    13: (-0.9935, -0.16407, 0.074089, -0.031472, 0.0095882, -0.0019407, 0.00025255, -2.0195e-05, 9.0125e-07, -1.7186e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.5748, None),  # 1
    (1.5979, 0.8123, 1.55),
    (5.1427, 0.1274, None),
    (21.005, 0.25, 1.67),
    (6.9885, 0.2521, None),  # 5
    (21.055, 0.2954, 1.55),
    (20.1726, 0.1584, None),
    (2229.6734, 0.325, 1.65),
    (500.0, 0.4308, None),
    (14.5906, 0.61, 1.67),  # 10
    (27.5815, 0.1212, None),
    (3.2256, 0.7981, 1.64),
    (1.8851, 0.4584, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.4537, None),  # 15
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
