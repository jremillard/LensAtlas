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

POSITIONS = {  # d2, d4, d5, d7, d8
    1: (21.62, 2.7, 0.0, 1.531, 0.6),
    2: (14.0, 1.1, 2.0, 1.343, 1.2),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-290.104, -1.5229e-05, 2.9716e-05, -4.9564e-06, 2.9132e-07),
    4: (0.2003, -1.4252e-05, 2.5238e-05, -3.8308e-06, 2.1154e-07),
    6: (-0.54772, 0.00050718, 3.256e-05, -6.0919e-06, -1.6366e-06),
    7: (-21.8737, 0.0098897, -0.0029123, 0.00057052, -5.0245e-05),
}  # fmt: skip


def rows(d2, d4, d5, d7, d8):
    """Surfaces 1 to 8: radius (0 is flat), thickness, index."""
    return [
        (0.0, 3.0, 1.514546),  # 1
        (0.0, d2, None),
        (90.325, 1.5, 1.4981),
        (-14.364, d4, None),
        (0.0, d5, None),  # 5
        (2.0282, 2.6, 1.4981),
        (-5.2236, d7, None),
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
table = rows(*POSITIONS[1])
lens = build(table, distance=DISTANCE)
out["magnification_1"] = magnification(lens)
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
