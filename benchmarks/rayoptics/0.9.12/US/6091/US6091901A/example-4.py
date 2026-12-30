"""Zoom lens, 8 elements, 28.02 to 131.94 mm, f/4.6 to 13.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d14, d16
    1: (1.75, 3.0, 13.39, 5.9958),
    2: (24.64, 12.14, 2.0, 66.796592),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (14.396, -0.00014263, -1.878e-06, 6.5434e-08, -2.4923e-09),
    14: (0.0, 7.4931e-05, 4.422e-07, -8.3272e-09, 3.0566e-10),
    16: (0.0, -7.5242e-05, 2.4318e-07, -7.364e-10, 7.0852e-13),
}  # fmt: skip


def rows(d4, d10, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-94.083, 1.2, 1.64873),  # 1
        (18.077, 0.62, None),
        (19.019, 4.68, 1.65266),
        (-66.921, d4, None),
        (-113.809, 1.0, 1.881),  # 5
        (28.739, 1.82, 1.847),
        (278.504, 0.8, None),
        (15.358, 2.14, 1.59856),
        (148.984, 0.58, None),
        (0.0, d10, None),  # 10
        (-34.46, 1.0, 1.8498),
        (57.762, 1.93, None),
        (49.572, 5.0, 1.48762),
        (-9.012, d14, None),
        (-12.763, 1.75, 1.697),  # 15
        (89.781, d16, None),  # 16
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
