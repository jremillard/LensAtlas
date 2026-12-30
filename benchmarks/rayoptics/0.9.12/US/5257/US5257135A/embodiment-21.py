"""Zoom lens, 7 elements, 28.8 to 68.5 mm, f/4.6 to 5.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d9, d15
    1: (1.0, 15.274, 7.0, 37.275203),
    2: (9.53, 7.322, 4.0, 45.066427),
    3: (17.371, 1.499, 1.0, 56.274566),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -2.3456e-07, -1.0141e-08, 3.4769e-12, 0.0, 0.0),
    3: (0.0, -2.4097e-06, -3.6614e-09, -2.1252e-11, 0.0, 0.0),
    4: (0.0, -6.7758e-07, 9.5443e-09, -1.7914e-11, 0.0, 0.0),
    5: (0.0, 1.8741e-05, -1.4929e-07, 5.1558e-10, -1.7733e-12, 3.4899e-15),
    7: (0.0, -4.0388e-05, 1.5626e-07, 1.168e-09, -7.7077e-12, 0.0),
    8: (0.0, -5.8961e-05, 1.0863e-07, -1.4602e-09, -2.6664e-12, 0.0),
    10: (0.0, 2.9501e-07, 1.2667e-07, -2.8963e-09, 2.5035e-11, 0.0),
    14: (0.0, 5.1316e-05, -7.3616e-08, -1.8229e-09, 0.0, 0.0),
    15: (0.0, 0.00011004, 1.9278e-07, 2.2629e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d8, d9, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (220.287, 2.0, 1.80741),  # 1
        (58.818, 1.2, None),
        (29.916, 6.0, 1.691),
        (158.683, d4, None),
        (186.126, 1.7, 1.72),  # 5
        (12.071, 5.3, None),
        (25.724, 2.9, 1.70055),
        (55.208, d8, None),
        (0.0, d9, None),
        (16.247, 4.5, 1.6968),  # 10
        (-30.0, 0.25, None),
        (-25.0, 1.3, 1.70055),
        (-335.105, 5.3, None),
        (-55.479, 4.0, 1.84666),
        (-115.388, d15, None),  # 15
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
