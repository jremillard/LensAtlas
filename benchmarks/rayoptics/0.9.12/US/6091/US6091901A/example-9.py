"""Zoom lens, 8 elements, 31.31 to 147.28 mm, f/4.6 to 13.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d14, d16
    1: (1.75, 2.62, 16.08, 5.990585),
    2: (30.96, 16.57, 2.0, 61.80599),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (107.49, -0.00015103, -2.2208e-06, 5.6034e-08, -2.0053e-09),
    14: (0.0, 2.0344e-05, 2.7207e-08, -3.6543e-09, 2.6537e-11),
    15: (-0.64042, 3.8297e-05, 4.8352e-09, 7.6473e-10, -1.1378e-11),
}  # fmt: skip


def rows(d4, d10, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (305.194, 1.2, 1.76503),  # 1
        (25.783, 0.59, None),
        (26.97, 2.82, 1.63935),
        (-110.82, d4, None),
        (-53.0, 1.0, 1.87482),  # 5
        (32.088, 1.97, 1.847),
        (-224.126, 0.2, None),
        (19.294, 2.1, 1.70277),
        (308.623, 0.55, None),
        (0.0, d10, None),  # 10
        (-131.454, 1.0, 1.84925),
        (25.106, 1.53, None),
        (48.293, 7.0, 1.49202),
        (-9.712, d14, None),
        (-10.519, 1.75, 1.73257),  # 15
        (-68.36, d16, None),  # 16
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
