"""Zoom lens, 10 elements, 3.01 to 65.577 mm, f/1.722 to 2.923. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.15  # no value depends on it

POSITIONS = {  # d5, d10, d14, d17, d19
    1: (0.7, 21.74, 8.31, 2.01, 4.768596),
    2: (17.33, 5.11, 2.616, 7.704, 4.775927),
    3: (20.298, 2.142, 6.307, 4.013, 4.795747),
}

ASPHERES = {  # surface: K, A4, A6
    8: (-5.45138, -0.000983644, -5.46488e-06),
    11: (0.22679, -0.000280073, 3.58391e-06),
    12: (2.53793, 0.000317578, 5.70393e-06),
    15: (-7.7652, 0.000150745, -2.00892e-06),
}  # fmt: skip


def rows(d5, d10, d14, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (34.72, 0.75, 1.80518),  # 1
        (19.74, 4.98, 1.58913),
        (-602.11, 0.15, None),
        (19.52, 2.83, 1.60311),
        (55.4, d5, None),  # 5
        (55.4, 0.62, 1.805),
        (4.49, 2.62, None),
        (-8.59, 0.8, 1.60602),
        (5.56, 2.0, 1.80518),
        (61.57, d10, None),  # 10
        (8.46, 3.2, 1.66546),
        (-16.89, 0.15, None),
        (99.8, 0.6, 1.80518),
        (10.29, d14, None),
        (14.88, 2.6, 1.60602),  # 15
        (-7.68, 0.7, 1.68893),
        (-15.27, d17, None),
        (0.0, 2.8, 1.51633),
        (0.0, d19, None),  # 19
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
