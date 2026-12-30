"""Miniature camera lens, 6 elements, 4.13 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.46542, -0.014581204, 0.008705034, -0.014847249, 0.012612933, -0.008804664, 0.003559367, -0.000892226),
    2: (0.71056, -0.014111299, -0.005245909, 0.004047902, -0.002590863, -0.012375923, 0.007638762, -0.001426917),
    3: (-22.609, 0.020556793, -0.035976439, -0.001687134, 0.038770133, -0.0667713, 0.032548795, -0.003662288),
    4: (17.99, -0.043934514, -0.022200911, -0.035502047, 0.060207325, -0.064609731, 0.027661633, -0.002145938),
    5: (-1.5114e+20, -0.09248646, -0.045574161, -0.053762377, -0.005138911, 0.027081161, 0.003309304, -0.002710886),
    6: (-62199000000.0, -0.050948956, 0.044212234, -0.14160336, 0.15183189, -0.087921452, 0.021313673, 4.08464e-05),
    7: (3.5092, -0.036141487, 0.048148728, 0.06881162, -0.057618975, -0.012950533, 0.020739406, -0.003853004),
    8: (-0.31029, 0.00490344, -0.036033887, 0.063556598, -0.036332377, 0.018238846, -0.003032461, -0.000135787),
    9: (-8.5482, 0.002948325, -0.18630786, 0.36302583, -0.43038263, 0.30137763, -0.11143538, 0.01654098),
    10: (-9.2853, -0.1613754, 0.24075179, -0.25740409, 0.1711458, -0.063895743, 0.0124, -0.000973),
    11: (-10.194, -0.1613754, 0.029497136, -0.002194327, -0.000215317, 1.01e-05, 6.85e-06, -6.53e-07),
    12: (-4.4395, -0.10569182, 0.016605359, -0.002939752, 0.00030622, -1.69e-05, 4.81e-07, -1.25e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.85, 0.377, 1.6575),  # 1
    (2.376, 0.256, None),
    (3.998, 0.707, 1.7294),
    (11.337, 0.279, None),
    (-1243.219, 0.199, 1.6456),  # 5
    (-1243.297, 0.218, None),
    (-2.978, 0.519, 1.53),
    (-1.47, 0.047, None),
    (-1.496, 0.265, 1.614),
    (-5.388, 0.177, None),  # 10
    (1.507, 0.981, 1.6047),
    (1.647, 0.646, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.63, None),  # 14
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
