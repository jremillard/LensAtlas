"""Miniature camera lens, 6 elements, 4.144 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.47137, -0.017181619, 0.007733177, -0.011400455, 0.01334309, -0.009900682, 0.003134459, -0.000355912),
    2: (0.52515, -0.026105622, -0.002318567, 0.008124999, -0.001280706, -0.013022583, 0.00818152, -0.001530936),
    3: (-7.3093, 0.004510863, -0.03833963, 0.003269011, 0.037087199, -0.071955187, 0.033393549, -0.002875019),
    4: (12.054, -0.056946547, -0.030173308, -0.035619426, 0.059416211, -0.067238207, 0.02782825, -0.001445208),
    5: (0.0, -0.083578444, -0.035575375, -0.060592176, -0.007492772, 0.028065076, 0.003562889, -0.00226018),
    6: (0.0, -0.047923024, 0.037424835, -0.14009273, 0.1529791, -0.087290183, 0.020999744, 2.47361e-06),
    7: (3.2634, -0.046912062, 0.05114375, 0.075117789, -0.056439929, -0.01139295, 0.020901991, -0.004407813),
    8: (-0.31995, 0.007363048, -0.035809622, 0.061955744, -0.036520736, 0.018274701, -0.002882225, -5.06574e-06),
    9: (-12.146, 0.012272742, -0.1952385, 0.36124319, -0.43157231, 0.3016507, -0.11159027, 0.016765666),
    10: (-13.531, -0.16041764, 0.23689603, -0.25765774, 0.171374, -0.063735663, 0.0124, -0.000986),
    11: (-9.0882, -0.16041764, 0.03112275, -0.0022309, -0.0002711, 1.39e-05, 7.62e-06, -7.15e-07),
    12: (-4.7418, -0.10887968, 0.016534044, -0.002962536, 0.000319191, -1.76e-05, 3.97e-07, -6.5e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.829, 0.313, 1.707),  # 1
    (2.2, 0.248, None),
    (2.842, 0.405, 1.7048),
    (5.048, 0.317, None),
    (15.614, 0.307, 1.6112),  # 5
    (15.498, 0.199, None),
    (-2.867, 0.551, 1.53),
    (-1.473, 0.048, None),
    (-1.797, 0.249, 1.614),
    (-8.03, 0.211, None),  # 10
    (1.373, 0.904, 1.5241),
    (1.606, 0.743, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.721, None),  # 14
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
