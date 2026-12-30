"""Zoom lens, 8 elements, 3.7 to 11 mm, f/2.8 to 4.71. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.18  # no value depends on it

POSITIONS = {  # d4, d11, d13, d15
    1: (11.113, 3.264, 2.395, 1.401038),
    2: (4.73, 7.269, 2.146, 1.393555),
    3: (1.5, 14.682, 0.589, 1.350306),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.8465, 0.0010709, 1.5594e-06, 4.0992e-06, -1.4072e-07, 0.0),
    6: (-0.00361, -0.0010102, 0.00013282, -6.1751e-05, 8.9979e-06, 0.0),
    12: (-0.81426, -0.00022753, 2.2152e-05, -2.0494e-06, -2.4795e-07, 3.1566e-08),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (26.372, 0.8, 1.6935),  # 1
        (3.261, 1.306, None),
        (5.374, 1.643, 1.84666),
        (8.587, d4, None),
        (0.0, 0.1, None),  # 5
        (6.44, 2.7, 1.58313),
        (21.791, 0.992, 1.8042),
        (-17.258, 0.8, 1.84666),
        (9.052, 0.461, None),
        (32.852, 1.185, 1.8042),  # 10
        (-8.295, d11, None),
        (8.698, 1.151, 1.5251),
        (40.251, d13, None),
        (0.0, 1.7, 1.5168),
        (0.0, d15, None),  # 15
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
