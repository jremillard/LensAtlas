"""Miniature camera lens, 5 elements, 3.98 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.3972, -0.01142, 0.20312, -1.0321, 3.0755, -5.6766, 6.5164, -4.5506, 1.7555, -0.28559),
    2: (-86.8528, -0.19489, -0.62836, 5.4208, -16.531, 28.752, -31.017, 20.535, -7.6458, 1.225),
    3: (-44.592, -0.26756, -0.11171, 4.6191, -16.919, 33.469, -40.617, 30.221, -12.628, 2.267),
    4: (11.2116, -0.020743, 0.018765, 0.74443, -0.69738, -6.985, 25.775, -38.576, 27.469, -7.533),
    5: (-90.2334, -0.21772, 0.51731, -2.0694, 4.4244, -3.4059, -6.0195, 16.915, -15.499, 5.2171),
    6: (-99.0, -0.1721, 0.14519, -0.62394, 1.782, -3.346, 3.9183, -2.7693, 1.0848, -0.17896),
    7: (99.0, -0.15142, 0.34726, -0.9639, 1.4375, -1.3172, 0.71265, -0.20425, 0.024366, -0.00023484),
    8: (-1.281, 0.029501, -0.05333, 0.17671, -0.35434, 0.36733, -0.20514, 0.063388, -0.010264, 0.00068155),
    9: (-3.7142, -0.017091, -0.085953, 0.10673, -0.050251, 0.012274, -0.001541, 6.1942e-05, 5.8585e-06, -5.354e-07),
    10: (-99.0, 0.058521, -0.096404, 0.063492, -0.025666, 0.0065375, -0.0010483, 0.00010143, -5.2616e-06, 1.0763e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.4395, 0.7603, 1.55),  # 1
    (3.4104, 0.0231, None),
    (3.7874, 0.246, 1.67),
    (3.3167, 0.4721, None),
    (-15.0718, 0.4003, 1.55),  # 5
    (221.4211, 0.2781, None),
    (233.3901, 0.5461, 1.55),
    (-1.4613, 0.4579, None),
    (-0.8582, 0.4007, 1.54),
    (-3.1413, 0.3618, None),  # 10
    (0.0, 0.21, 1.52),
    (0.0, 0.3432, None),  # 12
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
