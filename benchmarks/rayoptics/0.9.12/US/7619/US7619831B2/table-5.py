"""Zoom projection lens, 11 elements, 15.91 to 30.74 mm, f/2.29 to 3.32. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d9, d20, d22
    1: (21.27, 34.0, 0.4992923),
    2: (7.28, 46.57, 0.4846322),
    3: (1.03, 57.47, 0.4747714),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-13.955, 4.4147e-05, -7.1947e-08, 4.2256e-10, -1.1748e-12, 2.2963e-15),
    15: (-106.1, 1.9459e-05, 8.2785e-08, -1.0865e-10, 0.0, 0.0),
}  # fmt: skip


def rows(d9, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (53.818, 2.0, 1.8061),  # 1
        (13.821, 5.07, None),
        (-61.576, 1.8, 1.72916),
        (33.133, 6.44, 1.64769),
        (-40.852, 4.76, None),  # 5
        (-14.816, 2.0, 1.8042),
        (-30.485, 0.2, None),
        (446.03, 3.03, 1.72825),
        (-51.607, d9, None),
        (23.959, 5.26, 1.497),  # 10
        (-110.028, 0.2, None),
        (69.238, 3.4, 1.48749),
        (293.035, 6.47, None),
        (-25.161, 4.0, 1.80139),
        (-101.098, 0.2, None),  # 15
        (39.067, 6.95, 1.497),
        (-21.172, 0.2, None),
        (427.2, 1.2, 1.7859),
        (17.972, 7.56, 1.48749),
        (-47.501, d20, None),  # 20
        (0.0, 3.0, 1.48745),
        (0.0, d22, None),  # 22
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
