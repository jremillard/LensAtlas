"""Zoom lens, 8 elements, 100 to 197.96 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16
    1: (129.08, 148.412084),
    2: (83.05, 165.127491),
    3: (4.85, 221.352447),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -7.1862e-08, -1.393e-11, 1.276e-15, -4.8728e-19),
}  # fmt: skip


def rows(d6, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (533.52, 11.42, 1.49171),  # 1
        (90.51, 28.45, None),
        (386.78, 11.42, 1.49171),
        (84.96, 24.9, None),
        (107.91, 15.73, 1.69895),  # 5
        (204.89, d6, None),
        (198.56, 9.92, 1.60311),
        (-997.17, 0.61, None),
        (87.26, 12.14, 1.51633),
        (291.14, 11.84, None),  # 10
        (94.15, 11.49, 1.51633),
        (359.69, 3.83, None),
        (-295.94, 16.58, 1.80518),
        (74.85, 5.18, None),
        (616.99, 14.22, 1.6668),  # 15
        (-99.5, d16, None),  # 16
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
