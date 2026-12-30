"""Zoom lens, 7 elements, 9 to 27 mm, f/2.8 to 4.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.45  # no value depends on it

POSITIONS = {  # d2, d8, d9, d13, d15, d21
    1: (1.0, 21.927, 15.138, 4.178, 2.0, 1.289921),
    2: (10.862, 12.065, 7.434, 10.022, 3.861, 1.289828),
    3: (19.927, 3.0, 1.5, 12.418, 7.399, 1.289728),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, -5.3935e-05, 4.1946e-08, -9.5303e-10, 1.0291e-11),
}  # fmt: skip


def rows(d2, d8, d9, d13, d15, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (56.3926, 4.5069, 1.6968),  # 1
        (0.0, d2, None),
        (61.3654, 1.6283, 1.60311),
        (16.844, 4.4851, None),
        (-118.1919, 1.382, 1.51633),  # 5
        (14.0448, 5.9891, None),
        (18.2335, 3.0078, 1.84666),
        (25.3491, d8, None),
        (0.0, d9, None),
        (28.4847, 4.727, 1.72916),  # 10
        (-18.6604, 0.1186, None),
        (-17.0347, 0.9, 1.84666),
        (-75.5981, d13, None),
        (114.218, 3.4652, 1.56384),
        (-19.3116, d15, None),  # 15
        (0.0, 21.0, 1.51633),
        (0.0, 1.0, None),
        (0.0, 1.0, 1.51),
        (0.0, 1.0, None),
        (0.0, 0.8, 1.523),  # 20
        (0.0, d21, None),  # 21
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
