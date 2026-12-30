"""Zoom lens, 9 elements, 35.9 to 67.7 mm, f/2.9 to 3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d17
    1: (43.504, 45.84109),
    2: (17.845, 54.59211),
    3: (0.8, 65.5467),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -9.7815e-06, -6.6935e-09, -9.0242e-12, -2.1336e-14),
}  # fmt: skip


def rows(d6, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (56.5264, 1.99, 1.72916),  # 1
        (28.8696, 9.632, None),
        (-294.52, 1.691, 1.6516),
        (45.7141, 4.928, None),
        (46.5958, 3.8, 1.834),  # 5
        (174.9368, d6, None),
        (62.4073, 2.0, 1.49216),
        (141.992, 0.1, None),
        (30.7359, 5.2, 1.617),
        (-90.4209, 3.753, None),  # 10
        (44.6883, 4.121, 1.7432),
        (-75.2903, 1.02, 1.7495),
        (52.6476, 1.138, None),
        (266.1049, 1.0, 1.7847),
        (22.2006, 4.5, None),  # 15
        (-76.086, 3.383, 1.68893),
        (-28.7101, d17, None),  # 17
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
