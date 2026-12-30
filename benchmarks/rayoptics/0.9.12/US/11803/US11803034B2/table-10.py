"""Telephoto lens, 9 elements, 14 to 8 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.4  # no value depends on it

POSITIONS = {  # d7, d13, d17
    1: (0.3, 0.514, 4.221),
    2: (2.983, 1.831, 0.224),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    4: (-11.8837, 0.01441, -0.0032, 0.000837, -0.00018, 2.2e-05, -6e-07, -8.2e-08),
    5: (0.0, 0.024766, -0.01887, 0.017873, -0.01561, 0.008554, -0.00248, 0.000286),
    6: (0.0, -0.00582, -0.01116, 0.010063, -0.01143, 0.007302, -0.00233, 0.000286),
    7: (0.0, -0.03675, 0.00808, -0.01428, 0.010027, -0.00389, 0.000685, -3.5e-05),
    8: (0.0, -0.00421, 0.001615, -0.00564, 0.005623, -0.00328, 0.000968, -0.00012),
    9: (0.0, -0.01164, -0.00545, 0.022144, -0.02295, 0.012424, -0.00365, 0.000438),
    10: (0.0, 0.033383, -0.01622, 0.038067, -0.0487, 0.036219, -0.01379, 0.002052),
    11: (-55.4169, 0.049004, -0.01431, 0.044646, -0.05833, 0.035015, -0.00538, -0.00116),
    12: (0.0, -0.01336, -0.00582, 0.022157, -0.01645, -0.00812, 0.014119, -0.00441),
    13: (0.0, 0.005399, -0.00501, 0.00432, -0.00062, -0.00255, 0.000524, 0.000248),
    14: (0.0, 0.028485, 0.003252, -0.00119, -0.00582, 0.006387, -0.00363, 0.000766),
    15: (0.0, 0.011308, 0.055635, -0.02099, -0.04244, 0.052059, -0.02276, 0.003557),
    16: (0.0, -0.07162, 0.114214, -0.07519, -0.01932, 0.052773, -0.02542, 0.004033),
    17: (0.0, -0.05833, 0.049011, -0.04512, 0.028911, -0.01099, 0.002313, -0.00021),
}  # fmt: skip


def rows(d7, d13, d17):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (0.0, 3.5, 1.723),  # 1
        (0.0, 3.5, 1.723),
        (0.0, 0.8, None),
        (4.8689049, 1.994, 1.546),
        (3.62173711, 0.116, None),  # 5
        (2.60002888, 0.528, 1.667),
        (2.1174067, d7, None),
        (2.43338118, 1.394, 1.546),
        (-9.6505006, 0.03, None),
        (-15.678798, 0.3, 1.667),  # 10
        (10.7285859, 0.03, None),
        (7.98602466, 0.744, 1.546),
        (28.6477292, d13, None),
        (-4.8839204, 1.0, 1.667),
        (-2.7672977, 0.134, None),  # 15
        (-3.0550594, 0.765, 1.546),
        (7.30594698, d17, None),
        (0.0, 0.21, 1.518),
        (0.0, 1.173, None),  # 19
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
