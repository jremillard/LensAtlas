"""Zoom lens, 4 elements, 5.41072 to 16.01169 mm, f/2.8455 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.27  # no value depends on it

POSITIONS = {  # d4, d9
    1: (19.41025, 6.59089),
    2: (10.42151, 8.30259),
    3: (0.80861, 13.6945),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.00046231, -9.309e-06, 5.9496e-08),
    2: (0.0, 0.00022771, -2.1739e-06, -3.959e-07),
    3: (0.0, -0.00071846, -1.2111e-05, -2.4843e-07),
    4: (0.0, -0.00071646, -1.4283e-05, -4.2107e-08),
    6: (0.0, -0.00067488, -1.4547e-05, -8.4502e-06),
    7: (0.0, -0.0012345, -2.0213e-05, -4.5953e-09),
    9: (0.0, 0.0036259, 0.00023086, 2.6515e-06),
}  # fmt: skip


def rows(d4, d9):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (76.7196, 1.2, 1.788),  # 1
        (6.6378, 3.0972, None),
        (10.9897, 1.2062, 1.84666),
        (18.4564, d4, None),
        (0.0, 0.8, None),  # 5
        (5.1898, 3.8593, 1.6935),
        (-9.7019, 0.0, None),
        (-104700.0, 0.8, 1.80518),
        (5.8643, d9, None),
        (0.0, 1.44, 1.54771),  # 10
        (0.0, 0.8, None),
        (0.0, 0.8, 1.51633),
        (0.0, 1.0, None),  # 13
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
