"""Zoom lens, 9 elements, 1 to 7.6 mm, f/1.8 to 2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d14, d18, d20
    1: (0.13, 2.37, 1.15, 1.42, 0.1778034),
    2: (1.47, 1.03, 0.59, 1.98, 0.184299),
    3: (2.25, 0.25, 1.15, 1.42, 0.1784635),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (3.1043, -0.051272, -0.010953, -0.015897, 0.0031265),
    18: (-0.094375, -0.0048662, -0.012034, -0.027018, -0.0012075),
}  # fmt: skip


def rows(d5, d11, d14, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (6.324, 0.1947, 1.80518),  # 1
        (3.165, 0.9027, 1.60311),
        (-87.4342, 0.0354, None),
        (2.8222, 0.5133, 1.6968),
        (8.483, d5, None),  # 5
        (4.9314, 0.0885, 1.7725),
        (0.9856, 0.4729, None),
        (-1.6895, 0.0885, 1.6968),
        (1.6999, 0.1593, None),
        (2.1174, 0.2655, 1.84666),  # 10
        (20.3479, d11, None),
        (0.0, 0.1947, None),
        (2.4625, 0.5133, 1.58313),
        (-5.2581, d14, None),
        (2.597, 0.0885, 1.84666),  # 15
        (1.2012, 0.0524, None),
        (1.3721, 0.6903, 1.58313),
        (-2.552, d18, None),
        (0.0, 0.9381, 1.51633),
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
