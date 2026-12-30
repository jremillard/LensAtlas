"""Zoom lens, 10 elements, 1 to 9.5 mm, f/1.85 to 2.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d19
    1: (0.2, 3.34, 1.23, 1.137858),
    2: (3.32, 0.22, 1.23, 1.149182),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.01664, 0.001065, -0.002413),
    17: (0.0, 0.001917, -0.001041, -0.009156),
}  # fmt: skip


def rows(d5, d10, d13, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (8.874, 0.1562, 1.80518),  # 1
        (3.819, 0.625, 1.60311),
        (-106.663, 0.0521, None),
        (3.567, 0.4479, 1.7725),
        (9.694, d5, None),  # 5
        (3.249, 0.125, 1.883),
        (0.918, 0.5763, None),
        (-1.304, 0.125, 1.51742),
        (1.624, 0.2917, 1.84666),
        (-41.068, d10, None),  # 10
        (0.0, 0.2188, None),
        (3.348, 0.5312, 1.58313),
        (-5.727, d13, None),
        (3.485, 0.1458, 1.84666),
        (1.44, 0.0139, None),  # 15
        (1.496, 0.7812, 1.58313),
        (-2.804, 0.8333, None),
        (0.0, 0.8333, 1.51633),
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
print(json.dumps(out))
