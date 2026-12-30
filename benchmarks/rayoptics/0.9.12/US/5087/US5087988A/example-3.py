"""Zoom lens, 4 elements, 35.41 to 68.02 mm, f/5.8 to 9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d6, d8
    1: (1.15, 26.71, 5.953858),
    2: (2.69, 11.92, 30.88669),
    3: (9.77, 1.82, 51.12831),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 4.059e-05, 4.255e-07, 6.901e-18, 1.478e-28),
}  # fmt: skip


def rows(d2, d6, d8):
    """Surfaces 1 to 8: radius (0 is flat), thickness, index."""
    return [
        (27.46, 2.72, 1.497),  # 1
        (-162.71, d2, None),
        (0.0, 1.1, None),
        (-11.27, 2.46, 1.64769),
        (-136.16, 3.64, 1.71999),  # 5
        (-11.65, d6, None),
        (-30.69, 1.1, 1.497),
        (236.86, d8, None),  # 8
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
