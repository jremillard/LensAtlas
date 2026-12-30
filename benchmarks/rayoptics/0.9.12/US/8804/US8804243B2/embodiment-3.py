"""Zoom lens, 16 elements, 1 to 13.33 mm, f/1.84 to 3.39. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d13, d19, d21, d30
    1: (0.235, 5.657, 1.673, 0.568, 0.266771),
    2: (3.478, 2.414, 0.757, 1.483, 0.272102),
    3: (5.423, 0.47, 1.194, 1.047, 0.274832),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 0.000624953, -3.71727e-06, -3.06231e-07, 3.39224e-08),
    9: (0.0, -0.0010149, 0.00877267, -0.00295694, 0.0),
    10: (0.0, -0.00994911, 0.0173167, 0.000898786, -0.00292988),
    15: (0.0, -0.00278882, 0.000774261, 0.0, 0.0),
    16: (0.0, -0.00169391, 0.00104992, 6.78979e-06, -1.66932e-05),
    20: (0.0, -0.00835156, 0.00338207, -0.000357184, 0.000419672),
    21: (0.0, 0.0094568, 0.000930981, 0.000180279, 0.000466263),
    22: (0.0, 0.0164707, -0.00687438, 0.00150053, 0.00512418),
    23: (0.0, -0.0197999, 0.0100321, -0.0166741, 0.0159505),
    24: (0.0, -0.0186465, 0.000188216, 0.000427601, -0.000156154),
    28: (0.0, 0.0784114, -0.0322023, 0.0325477, -0.0160098),
}  # fmt: skip


def rows(d8, d13, d19, d21, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (-23.0876, 0.369, 2.001),  # 1
        (10.7436, 0.766, None),
        (8.3885, 1.248, 1.497),
        (-14.9748, 0.309, 2.0006),
        (-108.0341, 0.671, 1.72916),  # 5
        (-9.7869, 0.05, None),
        (7.4962, 0.854, 1.85135),
        (-34.1626, d8, None),
        (-33.5539, 0.218, 1.88202),
        (2.2944, 0.49, None),  # 10
        (-2.6256, 0.151, 1.883),
        (2.6692, 0.523, 1.94595),
        (-14.6013, d13, None),
        (0.0, 0.52, None),
        (4.3757, 0.795, 1.88202),  # 15
        (-7.5001, 0.101, None),
        (4.8761, 0.892, 1.497),
        (-3.3129, 0.151, 2.001),
        (5.2314, d19, None),
        (3.0224, 0.716, 1.55332),  # 20
        (-3.931, d21, None),
        (-4.7496, 0.235, 1.88202),
        (2.3488, 0.403, None),
        (2.6862, 1.191, 1.6935),
        (-2.8881, 0.151, 1.92286),  # 25
        (-3.8935, 0.671, None),
        (-19.1257, 0.661, 1.58313),
        (-3.9675, 0.426, None),
        (0.0, 0.567, 1.5168),
        (0.0, d30, None),  # 30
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
