"""Zoom lens, 11 elements, 19 to 55.38 mm, f/3.6 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.95  # no value depends on it

POSITIONS = {  # d6, d11, d14, d19
    1: (23.53, 2.54, 17.31, 37.501337),
    2: (2.5, 17.65, 2.2, 58.584259),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -3.3967e-05, -6.942e-08, 1.2246e-10, -9.4063e-13),
}  # fmt: skip


def rows(d6, d11, d14, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (32.68, 1.3, 1.67603),  # 1
        (15.632, 11.68, None),
        (-407.545, 1.25, 1.57135),
        (18.99, 1.75, None),
        (31.318, 2.67, 1.847),  # 5
        (59.821, d6, None),
        (46.984, 2.99, 1.52968),
        (-38.015, 0.1, None),
        (23.9, 3.84, 1.5131),
        (-29.23, 1.0, 1.84599),  # 10
        (-103.953, d11, None),
        (-48.128, 1.98, 1.80518),
        (-17.925, 1.2, 1.74152),
        (38.262, d14, None),
        (359.48, 2.91, 1.63912),  # 15
        (-24.482, 0.1, None),
        (-5929.342, 4.11, 1.55394),
        (-14.721, 1.1, 1.80518),
        (-50.114, d19, None),  # 19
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
