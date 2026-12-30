"""Zoom lens, 9 elements, 5.97 to 16.88 mm, f/2.61 to 4.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.3  # no value depends on it

POSITIONS = {  # d7, d15, d17, d19
    1: (19.15, 4.913, 3.979, 1.000517),
    2: (7.743, 9.215, 4.673, 1.000124),
    3: (1.892, 19.304, 3.074, 1.000468),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    4: (0.0, -0.000328735, -3.95505e-06, 1.71512e-09, -5.76704e-09, 1.88632e-10, -5.01533e-12, 8.46845e-14, -9.53474e-16),
    9: (0.0, -9.8168e-05, 2.13804e-07, -7.01685e-08, 1.49964e-09, 0.0, 0.0, 0.0, 0.0),
    15: (0.0, 0.000102941, 1.46109e-05, -1.82418e-06, 8.25168e-08, 0.0, 0.0, 0.0, 0.0),
    16: (0.0, 1.53668e-05, 6.06988e-07, 1.88462e-08, -3.07013e-10, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d15, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (36.729, 1.2, 1.713),  # 1
        (9.038, 1.74, None),
        (15.598, 1.2, 1.7433),
        (7.056, 3.7, None),
        (13.749, 3.39, 1.68893),  # 5
        (-53.4, 1.0, 1.835),
        (64.604, d7, None),
        (0.0, 1.0, None),
        (9.192, 1.87, 1.7725),
        (45.61, 0.87, None),  # 10
        (12.64, 2.45, 1.84666),
        (5.0, 2.68, 1.58913),
        (6.947, 0.4, None),
        (14.423, 1.65, 1.48749),
        (-28.923, d15, None),  # 15
        (21.317, 1.96, 1.63854),
        (282.8, d17, None),
        (0.0, 1.43, 1.5168),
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
