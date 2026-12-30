"""Zoom lens, 9 elements, -4.063 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.2  # no value depends on it

POSITIONS = {  # d6, d12, d20
    1: (0.6455099, 4.241146, 0.8440608),
    2: (0.2657847, 2.1822547, 3.2828722),
    3: (0.5489867, 0.5402629, 4.6416292),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    4: (5.86, -0.0159, 0.0233, -0.0454, 0.0387, 0.00466, -0.00508),
    6: (-4.37, -0.0546, 0.0246, -0.0117, 0.00339, -0.000529, 3.46e-05),
    7: (2.33, -0.00275, 0.00695, -0.00362, 0.00116, -0.000187, 1.11e-05),
    8: (4.92, -0.0113, -0.00332, 0.00147, 0.000155, 2.68e-05, 9.25e-07),
    9: (-6.25, -0.16, 0.035, 0.00639, -0.0034, 0.000485, -2.49e-05),
    10: (-0.742, 0.0456, -0.0143, 0.00475, -0.000513, 1.99e-05, -6.77e-07),
    11: (-4.96, 0.0529, -0.00921, 0.000597, 4.2e-05, -7.27e-06, 2.25e-07),
    12: (0.322, -0.00241, 0.00138, -0.000386, 5.96e-05, -4.22e-06, 1.48e-07),
    13: (0.771, -0.00956, -0.00366, -0.00046, -0.000174, -3.24e-05, -1.32e-06),
    14: (-5.61, -0.0238, 0.00209, 9e-06, -0.000599, 0.000192, -1.78e-05),
    15: (3.23, -0.102, -0.00147, -0.00323, 0.00635, -0.00222, 0.000209),
    16: (-0.321, -0.174, 0.0272, -0.0211, 0.0121, -0.00318, 0.000319),
    17: (-4.03, -0.022, 0.0819, -0.0815, 0.0386, -0.00928, 0.000887),
    18: (-5.26, -0.0275, 0.0479, -0.0196, 0.00719, -0.0016, 0.000116),
    19: (-5.8, 2.64e-05, -0.00221, -0.000748, 0.000503, -8.98e-05, 4.32e-06),
    20: (-4.56, 0.00108, -0.00199, 0.000298, -4.02e-05, 1.87e-06, -1.25e-08),
}  # fmt: skip


def rows(d6, d12, d20):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (0.0, 3.6, 1.5168),  # 1
        (0.0, 0.330586, None),
        (0.0, 0.0999981, None),
        (4.7924242, 1.1967433, 1.497),
        (-1.013965, 1.7822256, 1.56883),  # 5
        (-2.0859, d6, None),
        (22.0437595, 2.3410094, 1.84666),
        (-8.996822, 1.0534341, None),
        (-0.9485915, 1.5898679, 1.6968),
        (-1.3216959, 0.3701573, None),  # 10
        (-5.5587778, 3.7374191, 1.713),
        (-8.3626145, d12, None),
        (2.792356, 2.1533553, 1.497),
        (-2.0953558, 0.1026413, None),
        (3.5431426, 0.50001, 1.70154),  # 15
        (1.7026495, 0.954751, None),
        (-0.8004187, 0.5014478, 1.84666),
        (-1.6741317, 0.1064285, None),
        (1.326102, 2.1648015, 1.713),
        (1.8840294, d20, None),  # 20
        (0.0, 0.3, 1.5168),
        (0.0, 0.8992454, None),  # 22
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
print(json.dumps(out))
