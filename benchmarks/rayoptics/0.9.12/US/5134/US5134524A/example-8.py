"""Zoom lens, 11 elements, 1 to 5.57 mm, f/1.8 to 2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d17, d23
    1: (0.22, 1.27, 0.67, 0.930459),
    2: (1.96, 0.53, 0.48, 1.118818),
    3: (2.99, 0.1, 0.96, 0.640732),
}

ASPHERES = {  # surface: K, A4, A6, A8
    21: (0.0, 0.07957, -0.03245, 0.02874),
}  # fmt: skip


def rows(d5, d10, d17, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (10.13, 0.139, 1.80518),  # 1
        (3.702, 0.526, 1.51633),
        (-10.679, 0.021, None),
        (2.925, 0.354, 1.65844),
        (9.619, d5, None),  # 5
        (41.703, 0.086, 1.834),
        (0.806, 0.23, None),
        (-0.955, 0.086, 1.51823),
        (1.295, 0.247, 1.84666),
        (-3.49, d10, None),  # 10
        (0.0, 0.09, None),
        (4.396, 0.333, 1.6968),
        (-1.8, 0.066, None),
        (-1.383, 0.086, 1.80518),
        (-3.529, 0.016, None),  # 15
        (1.871, 0.161, 1.51633),
        (6.281, d17, None),
        (3.08, 0.086, 1.84666),
        (1.467, 0.024, None),
        (1.61, 0.462, 1.62299),  # 20
        (-1.903, 0.537, None),
        (0.0, 0.645, 1.51633),
        (0.0, d23, None),  # 23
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
