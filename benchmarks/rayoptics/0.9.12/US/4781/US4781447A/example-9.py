"""Zoom lens, 7 elements, 39.1 to 73.7 mm, f/3.6 to 6.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d11, d13
    1: (11.668, 1.779, 7.368522),
    2: (5.929, 19.086, 7.3555),
    3: (1.748, 42.839, 7.322288),
}

ASPHERES = {  # surface: K, A4, A6
    12: (-704.8483, 1.71158e-06, -1.33957e-09),
}  # fmt: skip


def rows(d7, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (14.071, 2.03, 1.8061),  # 1
        (49.5, 0.6, None),
        (-47.749, 0.8, 1.6),
        (13.21, 5.62, None),
        (40.11, 0.75, 1.84666),  # 5
        (17.537, 2.78, 1.7725),
        (-26.007, d7, None),
        (-51.664, 3.35, 1.62004),
        (-17.76, 2.5, None),
        (-14.873, 1.33, 1.7725),  # 10
        (137.758, d11, None),
        (252.847, 8.08, 1.491),
        (-44.727, d13, None),  # 13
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
