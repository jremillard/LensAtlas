"""Zoom lens, 4 elements, 36 to 68 mm, f/4.6 to 6.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8
    1: (16.763, 45.091191),
    2: (8.711, 56.274555),
    3: (3.23, 70.653827),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (-0.02323, -4.696e-05, 1.897e-07, -1.0218e-08, 9.212e-11, 9.8648e-14),
    5: (0.3064, -4.4294e-05, -3.2517e-07, -6.3065e-10, -7.4042e-12, -1.7854e-14),
    7: (0.001, 9.0729e-05, -1.4917e-07, -9.666e-09, -6.1239e-11, -2.532e-13),
    8: (-0.06101, 0.00017872, 4.1747e-07, 8.2935e-09, -5.523e-10, 9.684e-12),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 8: radius (0 is flat), thickness, index."""
    return [
        (44.396, 0.955, 1.744),  # 1
        (11.653, 4.801, None),
        (25.75, 3.11, 1.5834),
        (83.136, d4, None),
        (12.431, 5.638, 1.5168),  # 5
        (-61.232, 4.299, None),
        (-43.59, 3.459, 1.84666),
        (304.102, d8, None),  # 8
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
