"""Zoom lens, 7 elements, 4.513 to 12.897 mm, f/2.61 to 4.49. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.23  # no value depends on it

POSITIONS = {  # d4, d11, d13, d18
    1: (12.5915, 2.53628, 0.92173, 1.209637),
    2: (3.9697, 7.22258, 1.5074, 1.209933),
    3: (1.5, 13.31431, 0.99736, 1.209427),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.0010782, 2.8661e-05, -4.2769e-06),
    6: (0.0, -2.4989e-05, -1.3301e-05, 4.1349e-07),
    11: (0.0, 0.0027617, -4.5942e-05, 2.1334e-05),
}  # fmt: skip


def rows(d4, d11, d13, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (88.1913, 0.7, 1.7725),  # 1
        (4.6149, 2.0, None),
        (8.105, 1.8, 1.84666),
        (16.5728, d4, None),
        (0.0, 1.2, None),  # 5
        (5.7305, 2.5, 1.8061),
        (-12.0, 0.7, 1.84666),
        (12.1053, 0.5, None),
        (11.4889, 0.7, 1.801),
        (5.4, 2.0, 1.6935),  # 10
        (16.7663, d11, None),
        (38.7731, 1.8, 1.65844),
        (-15.0285, d13, None),
        (0.0, 0.8, 1.51633),
        (0.0, 1.5, 1.54771),  # 15
        (0.0, 0.8, None),
        (0.0, 0.75, 1.51633),
        (0.0, d18, None),  # 18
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
