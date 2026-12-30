"""Zoom lens, embodiment 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 0.05  # no value depends on it

POSITIONS = {  # d2, d11, d17, d22, d29
    1: (1.13, 0.19, 3.85, 2.3, 1.729729),
    2: (1.13, 2.69, 1.35, 1.39, 2.641717),
    3: (1.13, 3.76, 0.28, 2.92, 1.107926),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    19: (-1.06095, 0.000672813, -0.00170127, 0.00273867, -0.000707303),
}  # fmt: skip


def rows(d2, d11, d17, d22, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (7.2491, 0.3011, 1.60311),  # 1
        (4.8359, d2, None),
        (0.0, 0.2125, 1.523),
        (0.0, 0.5845, 1.4165),
        (0.0, 0.2125, 1.523),  # 5
        (0.0, 0.1417, None),
        (7.9937, 0.2125, 1.84666),
        (3.9434, 0.7261, 1.60311),
        (-189.8373, 0.0354, None),
        (4.2844, 0.5756, 1.7725),  # 10
        (51.2942, d11, None),
        (4.0459, 0.1063, 1.883),
        (1.1525, 0.4343, None),
        (-1.5931, 0.1063, 1.6968),
        (2.7898, 0.1594, None),  # 15
        (3.237, 0.2834, 1.84666),
        (-8.9972, d17, None),
        (0.0, 0.21, None),
        (4.87464, 0.673, 1.58313),
        (-2.7974, 0.0705, None),  # 20
        (-2.2248, 0.1594, 1.7725),
        (-3.5587, d22, None),
        (7.6081, 0.124, 1.84666),
        (2.2485, 0.549, 1.51742),
        (-7.2195, 0.0354, None),  # 25
        (4.3184, 0.4073, 1.51633),
        (-5.8237, 0.8855, None),
        (0.0, 0.8855, 1.51633),
        (0.0, d29, None),  # 29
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
