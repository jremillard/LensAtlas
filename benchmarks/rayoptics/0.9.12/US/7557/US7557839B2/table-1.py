"""Zoom lens, 9 elements, 5.97 to 21.15 mm, f/3.64 to 5.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.3  # no value depends on it

POSITIONS = {  # d7, d15, d17, d19
    1: (20.319, 3.689, 4.352, 1.001604),
    2: (7.783, 9.908, 4.692, 1.003071),
    3: (1.947, 23.459, 2.926, 1.006495),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    4: (0.0, -0.000274941, -5.96021e-06, 1.3088e-07, -9.13094e-09, 2.46942e-10, -8.17608e-12, 1.91779e-13, -2.16482e-15),
    9: (0.0, -0.000119782, -8.77949e-07, 3.16974e-08, -2.60476e-09, 0.0, 0.0, 0.0, 0.0),
    15: (0.0, 0.000111643, 1.9195e-07, -1.92037e-08, 9.51534e-08, 0.0, 0.0, 0.0, 0.0),
    16: (0.0, 7.18417e-06, 2.144e-06, -8.28991e-08, 1.44842e-09, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d15, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (28.071, 1.2, 1.834),  # 1
        (9.127, 1.65, None),
        (14.907, 1.2, 1.8061),
        (7.003, 2.64, None),
        (12.178, 3.42, 1.80518),  # 5
        (-177.17, 1.0, 1.834),
        (36.115, d7, None),
        (0.0, 1.0, None),
        (9.325, 1.96, 1.8042),
        (958.837, 0.81, None),  # 10
        (14.266, 1.69, 1.84666),
        (5.0, 2.58, 1.691),
        (6.522, 0.55, None),
        (31.124, 1.49, 1.48749),
        (-28.355, d15, None),  # 15
        (21.273, 2.06, 1.5168),
        (-50.734, d17, None),
        (0.0, 1.43, 1.5168),
        (0.0, d19, None),  # 19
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
