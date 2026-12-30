"""Zoom lens, 6 elements, 39.3 to 102.1 mm, f/3.62 to 8.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d13
    1: (1.5, 14.148, 7.90279),
    2: (6.815, 8.833, 19.817624),
    3: (13.574, 2.074, 55.113687),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (0.0, 0.0, 2.2545e-06, 0.0, 4.1368e-08, 0.0, -9.5522e-11, 0.0, -2.4177e-13, 0.0, -1.7429e-15, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, 0.0, 3.5042e-06, 0.0, 2.6666e-08, 0.0, -5.9025e-10, 0.0, -2.5201e-12, 0.0, 5.4898e-14, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, 0.0, -0.00012417, 0.0, -9.7074e-07, 0.0, 1.2044e-09, 0.0, 6.6132e-11, 0.0, -1.5556e-12, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, 0.0, -0.00010076, 0.0, -1.4758e-06, 0.0, 2.4553e-08, 0.0, -2.1049e-10, 0.0, -1.626e-12, 0.0, 6.5829e-16, 0.0, 5.8947e-17),
    10: (0.0, -0.00042559, 0.0002435, -4.1374e-05, 4.4517e-06, 7.3797e-08, -4.5062e-08, -4.2551e-10, 3.3908e-10, 7.9128e-12, -2.0278e-12, 6.0303e-16, 6.4064e-16, 1.0109e-16, 1.1619e-17),
    11: (0.0, -0.00040645, 0.00014149, -1.2074e-05, -2.4598e-07, 3.9639e-08, 4.1323e-08, -6.6676e-09, 1.0617e-10, 3.0611e-11, -1.393e-12, -1.5678e-15, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d9, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-24.637, 1.5, 1.80741),  # 1
        (-32.135, 0.5, None),
        (38.081, 2.0, 1.5168),
        (-177.382, d4, None),
        (22.727, 2.5, 1.84506),  # 5
        (17.03, 4.276, None),
        (-727.876, 4.9, 1.52307),
        (-14.259, 2.2, None),
        (0.0, d9, None),
        (-25.302, 2.758, 1.5834),  # 10
        (-20.895, 3.298, None),
        (-13.697, 1.0, 1.6779),
        (-124.022, d13, None),  # 13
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
