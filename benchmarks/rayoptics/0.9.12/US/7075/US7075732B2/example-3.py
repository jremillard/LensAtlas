"""Zoom lens, 8 elements, 5.84 to 22.504 mm, f/2.84 to 4.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.29  # no value depends on it

POSITIONS = {  # d6, d14, d16, d20
    1: (31.46, 3.53, 6.99, 0.9691857),
    2: (11.93, 12.82, 7.12, 0.9771895),
    3: (3.64, 33.1, 3.66, 1.228907),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.869, 7.72245e-06, 2.93661e-08, -1.6281e-09, -1.46177e-11),
    8: (-2.394, 2.73461e-05, -1.1135e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d14, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (38.881, 1.21, 1.72916),  # 1
        (12.531, 3.5, None),
        (21.795, 1.3, 1.7433),
        (8.298, 4.02, None),
        (16.122, 3.39, 1.84666),  # 5
        (36.855, d6, None),
        (0.0, 0.8, None),
        (15.694, 2.25, 1.7433),
        (34.961, 0.24, None),
        (9.281, 2.99, 1.757),  # 10
        (28.352, 1.46, 1.84666),
        (7.211, 1.27, None),
        (45.498, 2.83, 1.48749),
        (-16.301, d14, None),
        (19.658, 2.7, 1.497),  # 15
        (-120.48, d16, None),
        (0.0, 1.3, 1.54771),
        (0.0, 0.8, None),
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
