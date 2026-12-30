"""Zoom lens, 8 elements, 5.8 to 22.5 mm, f/2.84 to 4.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.29  # no value depends on it

POSITIONS = {  # d6, d14, d16, d20
    1: (30.62, 4.56, 5.79, 1.037871),
    2: (11.65, 13.89, 5.36, 1.327047),
    3: (3.2, 32.82, 2.99, 1.026307),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.841, -3.18836e-05, -2.83895e-07, 3.4226e-11, -3.52479e-11),
    8: (-6.573, 7.72043e-05, -8.85647e-07, 0.0, 0.0),
    15: (-17.194, 0.000223176, -2.70882e-06, 1.96635e-08, 0.0),
}  # fmt: skip


def rows(d6, d14, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (35.867, 1.24, 1.7859),  # 1
        (11.136, 3.38, None),
        (23.278, 1.3, 1.7433),
        (8.404, 3.03, None),
        (15.998, 3.11, 1.84666),  # 5
        (51.708, d6, None),
        (0.0, 0.8, None),
        (18.343, 2.11, 1.6935),
        (39.619, 0.05, None),
        (9.929, 4.62, 1.72),  # 10
        (41.025, 1.04, 1.84666),
        (8.029, 1.18, None),
        (26.936, 2.19, 1.497),
        (-15.731, d14, None),
        (19.932, 3.34, 1.48749),  # 15
        (-135.37, d16, None),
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
