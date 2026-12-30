"""Miniature camera lens, 7 elements, 3.882 mm, f/2.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-14.738, -0.073223, 0.04309, -0.0074697, -0.033619, 0.040476, -0.012483, -0.0021299),
    2: (-6.7988, -0.031021, -0.014443, 0.026634, -0.0075649, -0.012725, 0.013857, -0.0049058),
    3: (-1.1893, -0.050104, 0.039245, -0.024397, -0.0014966, 0.0053782, -0.0023208, -0.00083767),
    4: (0.0, -0.015887, 0.016673, -0.0096883, 0.0016052, -0.0051747, 0.00096789, 0.00014423),
    5: (0.0, -0.0020169, 0.017364, 0.0021438, 0.0013258, -0.001132, 0.00035693, 0.0),
    6: (0.0, -0.0014807, -0.0010178, -0.0023048, 0.0032164, 0.0, 0.0, 0.0),
    7: (0.0, -0.14557, 0.03867, -0.032337, 0.0070066, 0.0013787, -0.00061099, -0.00092463),
    8: (-35.208, -0.075187, 0.0084313, 0.0012854, 0.00033812, 0.00052295, -4.893e-05, 4.1105e-06),
    9: (-0.10647, -0.022368, 0.029067, -0.0046453, 0.00070148, 7.056e-06, 5.3787e-05, -2.783e-05),
    10: (-4.4399, -0.050858, 0.033399, -0.002046, -0.00031942, 2.0298e-05, -6.7726e-06, 1.8982e-06),
    11: (0.0, -0.033762, 0.0042073, -0.00066744, -8.2541e-05, -1.3494e-05, 9.7536e-07, 1.055e-06),
    12: (-209.16, -0.013041, -0.0035291, 0.00014031, 4.5462e-06, -3.9217e-06, -7.7407e-07, -1.2811e-08),
    13: (-7.6756, -0.029532, 0.00074083, 0.00023446, 2.1821e-05, -1.6326e-06, -4.9419e-07, -1.5412e-08),
    14: (-5.5568, -0.030757, 0.0046502, -0.00035992, -5.2451e-07, 2.3447e-06, -6.5807e-08, -2.3279e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.536, 0.24, 1.6713),  # 1
    (1.428, 0.1, None),
    (1.977, 0.545, 1.854),
    (16.029, 0.075, None),
    (9.274, 0.768, 1.5346),  # 5
    (-45.023, 0.574, None),
    (7.744, 0.206, 1.6509),
    (3.771, 0.198, None),
    (-4.361, 0.671, 1.5352),
    (-0.948, 0.03, None),  # 10
    (91.971, 0.34, 1.713),
    (8.073, 0.03, None),
    (3.344, 0.246, 1.5352),
    (0.927, 0.617, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.5, None),  # 16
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
