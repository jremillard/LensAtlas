"""Zoom lens, 6 elements, 5 to 14 mm, f/3.2 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.25  # no value depends on it

POSITIONS = {  # d4, d8
    1: (7.199, 0.5),
    2: (0.5, 7.99),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 0.00427646, -0.00016197, -1.04706e-05, 8.48132e-07, -1.61769e-08),
    2: (0.0, 0.00077841, 0.00087659, -7.08153e-06, -1.30187e-05, 6.67016e-07),
    3: (0.0, -0.00744448, 0.000907077, -2.58852e-05, -3.20149e-06, 1.08725e-07),
    4: (0.0, -0.00737076, 0.000881571, -5.34411e-05, -6.07481e-07, 3.95697e-08),
    7: (0.0, 0.0224737, -0.00314643, 0.00150939, -0.000587088, 8.03848e-05),
    8: (3.355488, 0.027011, -0.000508616, 0.00125927, -0.000435923, 8.03387e-05),
    9: (0.0, 0.000448534, -3.5604e-05, 2.4904e-06, -1.91488e-07, 0.0),
    11: (0.0, 0.00124689, -3.02562e-05, -2.99056e-06, 1.37899e-07, 1.70754e-07),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (60.804, 0.848, 1.625),  # 1
        (3.732, 1.298, None),
        (4.29, 1.293, 1.755),
        (5.348, d4, None),
        (2.882, 1.504, 1.625),  # 5
        (-11.442, 0.362, None),
        (-3.659, 0.8, 1.755),
        (-13.386, d8, None),
        (24.753, 2.173, 1.53),
        (0.0, 2.229, 1.53),  # 10
        (88.626, 2.571, None),
        (0.0, 0.52, 1.516),
        (0.0, 1.05, None),  # 13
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
