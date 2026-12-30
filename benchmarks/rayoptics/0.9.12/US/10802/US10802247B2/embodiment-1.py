"""Miniature camera lens, 6 elements, 4.176 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.54078, -0.0096938, 0.008457881, -0.012302508, 0.013523793, -0.009623513, 0.003240912, -0.000368274),
    2: (0.91616, -0.008893128, -0.000999652, 0.003735804, -0.000745652, -0.008418116, 0.006681433, -0.002421881),
    3: (-17.967, 0.01124694, -0.044306821, -0.000847593, 0.035175134, -0.064817831, 0.031550261, -0.004776326),
    4: (7.543, -0.056006192, -0.036379108, -0.032550417, 0.05433468, -0.061038304, 0.024949639, -0.000750386),
    5: (-2.4787e+19, -0.076166436, -0.042869981, -0.0538867, -0.005646528, 0.026241696, 0.003074222, -0.002476567),
    6: (-1289200000.0, -0.04355933, 0.048645288, -0.14222754, 0.14968923, -0.087556653, 0.020970591, 0.000917714),
    7: (3.8846, -0.031832295, 0.036036259, 0.066881457, -0.05699109, -0.011411163, 0.02199283, -0.004206309),
    8: (-0.27281, 0.010056991, -0.038003692, 0.055307509, -0.037082128, 0.016048925, -0.002528516, 0.000156128),
    9: (-4.9667, 0.019229968, -0.19039434, 0.36392416, -0.43517457, 0.30379244, -0.11049303, 0.016026038),
    10: (-3.8506, -0.15740573, 0.24317777, -0.25675788, 0.17089941, -0.063925219, 0.0123, -0.000965),
    11: (-9.8414, -0.15740573, 0.0310066, -0.002022737, -0.000274617, 1.14e-05, 7.23e-06, -6.53e-07),
    12: (-3.6329, -0.11240693, 0.016959929, -0.002943254, 0.000305333, -1.68e-05, 4.46e-07, -8.72e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.857, 0.41, 1.6955),  # 1
    (2.674, 0.267, None),
    (3.497, 0.412, 1.514),
    (6.768, 0.27, None),
    (-1401.035, 0.264, 1.6713),  # 5
    (-398.688, 0.205, None),
    (-3.013, 0.556, 1.7057),
    (-1.634, 0.079, None),
    (-1.494, 0.25, 1.614),
    (-4.131, 0.278, None),  # 10
    (1.64, 1.01, 1.5045),
    (1.7, 0.649, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.634, None),  # 14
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
