"""Disc reading optics, 2 lenses, NA 0.6, for substrates of 0.6 and 1.2 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 635.0  # nm
STOP = 5
EPD = 0.17  # no value depends on it
DISTANCE = 0.55  # of the object

POSITIONS = {  # d2, d4, d7, d8
    1: (23.9, 3.0, 1.51, 0.6),
    2: (14.51, 12.58, 1.32, 1.2),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-0.22769, -0.0014079, -0.00018562, -2.2586e-05, -2.487e-06),
    7: (-21.22, 0.011864, -0.0032315, 0.00089784, -6.5119e-05),
}  # fmt: skip


def rows(d2, d4, d7, d8):
    """Surfaces 1 to 8: radius (0 is flat), thickness, index."""
    return [
        (0.0, 3.0, 1.51455),  # 1
        (0.0, d2, None),
        (-156.0, 1.2, 1.8292),
        (-19.5513, d4, None),
        (0.0, 0.0, None),  # 5
        (2.4, 2.6, 1.69404),
        (-78.2277, d7, None),
        (0.0, d8, 1.58),  # 8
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["magnification_1"] = magnification(lens)
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
