"""Zoom lens, 6 elements, 7 to 20.2 mm, f/2.85 to 4.61. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.35  # no value depends on it

POSITIONS = {  # d4, d10, d12
    1: (16.8, 4.51, 4.54),
    2: (6.71, 5.26, 7.56),
    3: (0.5, 6.05, 13.36),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.352, -0.000127821, 3.81118e-07, -1.53718e-07, -3.01038e-10),
    6: (-0.663, -0.00028295, -1.04899e-06, -1.26909e-06, 0.0),
    7: (-0.563, -3.61449e-05, -1.05788e-05, -5.36698e-07, 0.0),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (60.375, 0.9, 1.8061),  # 1
        (5.749, 2.08, None),
        (9.939, 2.0, 2.00069),
        (19.633, d4, None),
        (0.0, 0.0, None),  # 5
        (6.733, 2.0, 1.58913),
        (-20.821, 0.1, None),
        (5.168, 1.7, 1.497),
        (7.903, 0.5, 2.00069),
        (3.793, d10, None),  # 10
        (21.078, 1.7, 1.52542),
        (-42.921, d12, None),
        (0.0, 0.86, 1.54771),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),  # 15
        (0.0, 0.5, None),  # 16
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
