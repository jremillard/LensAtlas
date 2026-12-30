"""Zoom lens, 10 elements, 36 to 101.995 mm, f/2.56 to 5.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d18
    1: (21.172, 7.086776),
    2: (8.391, 16.95952),
    3: (0.8, 33.56934),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-0.352659, -5.95315e-06, -2.05036e-08, -2.90188e-11, -2.54895e-14),
    17: (-0.28849, 8.65412e-06, 8.79603e-08, -5.11591e-10, 3.1711e-12),
}  # fmt: skip


def rows(d4, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (-60.334, 1.0, 1.835),  # 1
        (33.78, 0.925, None),
        (35.581, 3.947, 1.84666),
        (185.325, d4, None),
        (23.093, 8.677, 1.60342),  # 5
        (-174.678, 0.1, None),
        (24.442, 6.488, 1.60562),
        (-32.306, 0.8, 1.8074),
        (-235.039, 0.321, None),
        (-101.312, 1.0, 1.84666),  # 10
        (16.974, 3.759, 1.497),
        (-63.284, 1.0, None),
        (0.0, 12.52, None),
        (124.161, 7.988, 1.80518),
        (-12.663, 1.0, 1.883),  # 15
        (-105.217, 5.187, None),
        (-14.086, 1.0, 1.755),
        (-52.578, d18, None),  # 18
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
