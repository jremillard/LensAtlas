"""Zoom lens, 8 elements, 4.3 to 12.7 mm, f/2.8 to 4.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.21  # no value depends on it

POSITIONS = {  # d4, d11, d13, d15
    1: (12.341, 3.387, 1.684, 1.28891),
    2: (5.133, 7.171, 1.633, 1.287678),
    3: (1.5, 14.068, 0.617, 1.289011),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.917984, 0.00089031, 8.5045e-06, 5.2996e-07, -2.844e-09),
    6: (-0.0157, -0.0011022, -4.3928e-05, -1.4368e-05, 1.9844e-07),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (20.37, 0.8, 1.8042),  # 1
        (3.853, 1.381, None),
        (6.112, 1.676, 1.84666),
        (11.173, d4, None),
        (0.0, 0.1, None),  # 5
        (3.144, 0.8, 1.81474),
        (2.393, 1.341, 1.58913),
        (5.699, 0.8, 1.84666),
        (2.911, 1.194, None),
        (6.125, 1.356, 1.618),  # 10
        (-14.481, d11, None),
        (8.013, 1.222, 1.618),
        (31.092, d13, None),
        (0.0, 1.7, 1.618),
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
