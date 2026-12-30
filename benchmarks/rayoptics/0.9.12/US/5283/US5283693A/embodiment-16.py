"""Zoom lens, 4 elements, 36 to 68 mm, f/4.6 to 5.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8
    1: (22.594, 50.784238),
    2: (12.119, 62.353439),
    3: (4.5, 78.248633),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 3.8718e-05, -2.1571e-07, 3.23e-09, -2.4342e-11, 9.1443e-14),
    3: (0.0, -0.00011608, -2.206e-07, -2.8709e-09, -2.6145e-11, 2.7273e-14),
    4: (0.0, -9.188e-05, -4.4775e-08, -2.7018e-09, -2.5778e-12, 9.8691e-14),
    5: (0.0, -2.0259e-05, 4.0394e-08, -1.8199e-09, 1.3093e-11, -2.9344e-14),
    7: (0.0, 7.7628e-05, 1.3437e-07, -1.1352e-09, -8.1338e-13, 2.8776e-14),
    8: (0.0, 9.1946e-05, 2.4172e-07, 2.1566e-10, -4.2081e-12, 2.7705e-15),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 8: radius (0 is flat), thickness, index."""
    return [
        (-186.052, 1.5, 1.7425),  # 1
        (21.088, 5.796, None),
        (171.033, 4.189, 1.75),
        (-109.118, d4, None),
        (19.888, 6.964, 1.5817),  # 5
        (-52.105, 5.45, None),
        (-41.818, 5.8, 1.8335),
        (-151.715, d8, None),  # 8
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
