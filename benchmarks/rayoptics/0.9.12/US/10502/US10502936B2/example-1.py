"""Zoom lens, 11 elements, 1 to 3.305 mm, f/3.54 to 5.67. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.05  # no value depends on it

POSITIONS = {  # d3, d9, d17, d19, d21
    1: (0.03068, 1.08005, 0.25662, 0.51264, 0.68196),
    2: (0.77566, 0.30775, 0.1566, 0.22404, 1.79524),
    3: (1.42774, 0.09204, 0.12136, 0.94421, 1.74808),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 0.47944, -1.4666, 1.8528, -1.3866),
    7: (0.0, 0.43981, -1.3992, 1.1351, 0.0),
    11: (0.0, 0.51446, 0.71881, -1.1913, 10.246),
    12: (0.0, 0.67035, 0.28314, 0.0, 0.0),
    17: (0.0, 0.71443, 0.88606, 0.0, 0.0),
    18: (0.0, 5.1113, -30.659, 129.9, -311.06),
    19: (0.0, 4.8193, -23.742, 85.698, -168.26),
}  # fmt: skip


def rows(d3, d9, d17, d19, d21):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (2.7306, 0.0728, 1.846663),  # 1
        (2.0783, 0.3813, 1.6968),
        (15.1698, d3, None),
        (3.7389, 0.0607, 1.816),
        (0.6576, 0.4915, None),  # 5
        (-2.0572, 0.1214, 1.618),
        (12.1359, 0.0516, None),
        (1.5528, 0.1173, 1.92286),
        (3.8023, d9, None),
        (0.0, 0.091, None),  # 10
        (1.0879, 0.182, 1.6972),
        (2.5168, 0.0061, None),
        (0.7136, 0.182, 1.496997),
        (-2.4934, 0.0373, 1.903658),
        (1.7027, 0.0375, None),  # 15
        (2.2109, 0.1181, 1.59319),
        (-1.2592, d17, None),
        (-1.1103, 0.091, 1.58913),
        (12.1359, d19, None),
        (2.7306, 0.1006, 1.59319),  # 20
        (6.068, d21, None),
        (0.0, 0.0425, 1.5168),
        (0.0, 0.091, None),
        (0.0, 0.0425, 1.5168),
        (0.0, 0.0303, None),  # 25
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
