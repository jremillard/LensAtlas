"""Projection zoom lens, 5 elements, 79.289 to 120 mm, f/4.8 to 5.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d9
    1: (82.73, 164.88, 10.04779),
    2: (39.97, 206.24, 10.04203),
    3: (85.35, 164.88, 10.0769),
    4: (46.96, 206.24, 10.0939),
}

ASPHERES = {  # surface: K, A4, A6
    8: (-20.210812, 4.5398975e-06, -2.2885244e-09),
    9: (0.0, 6.796929e-07, 0.0),
}  # fmt: skip


def rows(d4, d7, d9):
    """Surfaces 1 to 9: radius (0 is flat), thickness, index."""
    return [
        (-42.809, 3.0, 1.713),  # 1
        (-1075.258, 7.0, None),
        (-43.782, 7.81, 1.80518),
        (-37.344, d4, None),
        (97.327, 2.5, 1.80518),  # 5
        (39.36, 9.0, 1.7),
        (-164.662, d7, None),
        (64.447, 7.0, 1.49176),
        (0.0, d9, None),  # 9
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
