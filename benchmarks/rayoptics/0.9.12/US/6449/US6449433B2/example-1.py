"""Zoom lens, 14 elements, 7.5 to 50.6 mm, f/2.55 to 3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.38  # no value depends on it

POSITIONS = {  # d5, d12, d22, d26, d28
    1: (1.0, 24.622, 1.0, 2.381, 2.108136),
    2: (28.553, 4.49, 7.0, 2.0, 2.113057),
    3: (40.964, 1.0, 1.0, 13.578, 2.123393),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -9.0791e-05, -2.7514e-07, -3.7035e-09),
    18: (0.0, 0.00028853, 1.2716e-06, 1.0778e-08),
}  # fmt: skip


def rows(d5, d12, d22, d26, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (63.832, 1.2, 1.74),  # 1
        (46.105, 4.909, 1.4931),
        (557.712, 0.1, None),
        (41.139, 3.518, 1.4931),
        (95.433, d5, None),  # 5
        (28.766, 0.8, 1.8042),
        (8.145, 6.254, None),
        (-24.683, 0.8, 1.80741),
        (408.759, 2.972, 1.84666),
        (-15.616, 0.727, None),  # 10
        (-12.222, 0.8, 1.5251),
        (-72.536, d12, None),
        (0.0, 0.8, None),
        (11.863, 2.033, 1.78831),
        (212.313, 5.251, None),  # 15
        (-66.079, 1.795, 1.48749),
        (-10.997, 0.8, 1.84666),
        (29.156, 0.1, None),
        (12.934, 3.092, 1.48749),
        (-19.433, 0.1, None),  # 20
        (-788.619, 4.662, 1.7985),
        (-27.115, d22, None),
        (23.066, 0.8, 1.85),
        (11.361, 3.5, None),
        (11.74, 1.826, 1.7985),  # 25
        (14.538, d26, None),
        (0.0, 3.0, 1.5168),
        (0.0, d28, None),  # 28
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
