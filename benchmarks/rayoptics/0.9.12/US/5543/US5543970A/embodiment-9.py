"""Zoom lens, 7 elements, 52.5 to 9.25 mm, f/2.42 to 1.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d9, d15, d17
    1: (25.463, 2.0, 6.0, 5.0, 10.260682),
    2: (11.793, 18.67, 2.777, 8.223, 10.263967),
    3: (2.0, 31.462, 5.813, 5.187, 10.264635),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, -0.00022871, -7.5052e-07, -3.9681e-08),
    10: (0.0, -1.9353e-05, -9.6393e-08, -2.4459e-10),
    14: (0.0, -0.00011181, -4.794e-08, -3.7355e-10),
}  # fmt: skip


def rows(d4, d8, d9, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (28.491, 1.5, 1.84666),  # 1
        (18.492, 1.3, None),
        (19.881, 5.0, 1.713),
        (-687.649, d4, None),
        (-34.322, 1.1, 1.7725),  # 5
        (8.45, 3.3, None),
        (18.69, 2.2, 1.84666),
        (54.429, d8, None),
        (0.0, d9, None),
        (13.743, 5.5, 1.67),  # 10
        (-103.35, 4.2, None),
        (-27.284, 1.3, 1.80518),
        (22.283, 1.7, None),
        (22.891, 4.3, 1.67),
        (-19.032, d15, None),  # 15
        (0.0, 5.0, 1.5168),
        (0.0, d17, None),  # 17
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
