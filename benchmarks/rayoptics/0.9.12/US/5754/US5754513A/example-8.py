"""Disc reading optics, 3 lenses, NA 0.6, for substrates of 0.6 and 1.2 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 635.0  # nm
STOP = 6
EPD = 0.18  # no value depends on it
DISTANCE = 0.55  # of the object

POSITIONS = {  # d2, d5, d8, d9
    1: (22.05, 3.0, 1.6, 0.6),
    2: (12.4, 12.83, 1.42, 1.2),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-0.46211, -0.00081009, -0.00018077, -2.3378e-05, -8.71e-06),
    8: (-20.447, 0.0091069, -0.0035507, 0.00078952, -6.8843e-05),
}  # fmt: skip


def rows(d2, d5, d8, d9):
    """Surfaces 1 to 9: radius (0 is flat), thickness, index."""
    return [
        (0.0, 3.0, 1.51455),  # 1
        (0.0, d2, None),
        (39.8985, 2.0, 1.80186),
        (13.6343, 3.0, 1.58701),
        (-17.4703, d5, None),  # 5
        (0.0, 0.0, None),
        (2.05, 2.6, 1.49005),
        (-5.187, d8, None),
        (0.0, d9, 1.58),  # 9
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
