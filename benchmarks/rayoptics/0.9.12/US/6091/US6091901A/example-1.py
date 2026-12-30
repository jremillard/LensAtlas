"""Zoom lens, 8 elements, 23.07 to 108.65 mm, f/4.6 to 13.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d14, d16
    1: (1.75, 3.0, 10.45, 6.008096),
    2: (18.15, 13.31, 2.0, 47.916025),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (6.0689, -7.823e-05, -2.9198e-06, 2.4093e-07, -2.0559e-09),
    14: (0.0, 0.00013212, 1.1836e-06, -1.955e-08, 1.1472e-09),
    16: (0.0, -0.00012768, 5.9753e-07, -2.6892e-09, 4.5436e-12),
}  # fmt: skip


def rows(d4, d10, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (395.08, 1.2, 1.78178),  # 1
        (16.176, 0.65, None),
        (17.088, 3.45, 1.70385),
        (-67.697, d4, None),
        (-31.42, 1.0, 1.87551),  # 5
        (17.757, 1.88, 1.847),
        (-179.302, 1.83, None),
        (15.81, 1.98, 1.61192),
        (-88.737, 0.2, None),
        (0.0, d10, None),  # 10
        (-14.921, 1.0, 1.847),
        (-130.115, 0.64, None),
        (64.398, 5.0, 1.58551),
        (-7.781, d14, None),
        (-10.657, 1.75, 1.881),  # 15
        (-10345.97, d16, None),  # 16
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
