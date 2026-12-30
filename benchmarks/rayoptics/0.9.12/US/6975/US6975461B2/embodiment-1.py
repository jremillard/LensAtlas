"""Zoom lens, 8 elements, 8 to 38 mm, f/2.8 to 4.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.4  # no value depends on it

POSITIONS = {  # d2, d8, d14, d20
    1: (0.6, 24.9, 5.22, 0.805185),
    2: (8.06, 11.88, 11.09, 0.807039),
    3: (11.43, 1.94, 22.34, 0.809825),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -4.4325e-06, -2.5463e-08, 0.0),
    10: (0.0, -0.00014676, -2.946e-07, -1.391e-07),
    11: (0.0, 7.6053e-06, -6.2878e-07, -1.1514e-07),
}  # fmt: skip


def rows(d2, d8, d14, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (19.473, 3.38, 1.43875),  # 1
        (-113.217, d2, None),
        (86.212, 0.9, 1.883),
        (8.44, 3.31, None),
        (-20.703, 0.8, 1.7725),  # 5
        (59.19, 0.62, None),
        (21.371, 2.59, 1.76182),
        (-44.775, d8, None),
        (0.0, 0.97, None),
        (10.661, 2.97, 1.497),  # 10
        (-24.72, 0.1, None),
        (7.605, 2.8, 1.497),
        (10.736, 1.44, 1.84666),
        (5.307, d14, None),
        (19.733, 2.8, 1.6968),  # 15
        (0.0, 5.64, None),
        (0.0, 1.6, 1.51633),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, d20, None),  # 20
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
