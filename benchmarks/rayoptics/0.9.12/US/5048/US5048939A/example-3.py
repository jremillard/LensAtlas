"""Zoom lens, 12 elements, 9.7 to 53.4 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.49  # no value depends on it

POSITIONS = {  # d5, d10, d12, d24
    1: (0.71, 13.99, 5.62, 4.392532),
    2: (13.9, 1.6, 4.82, 4.398684),
    3: (16.58, 2.74, 1.0, 4.399278),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-1.1678, -0.00016212, 7.8253e-07, -2.2671e-08, 1.2615e-10),
}  # fmt: skip


def rows(d5, d10, d12, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (51.03, 0.9, 1.8467),  # 1
        (27.47, 4.78, 1.5891),
        (-91.0, 0.2, None),
        (21.96, 2.77, 1.5891),
        (49.92, d5, None),  # 5
        (20.98, 0.85, 1.7432),
        (9.007, 2.78, None),
        (-13.96, 0.85, 1.7432),
        (10.34, 2.32, 1.8467),
        (305.8, d10, None),  # 10
        (-16.04, 0.85, 1.7215),
        (-75.46, d12, None),
        (13.8, 0.1, 1.492),
        (13.87, 3.15, 1.5891),
        (-79.02, 0.8, None),  # 15
        (0.0, 1.8, None),
        (13.47, 3.68, 1.5891),
        (-34.56, 0.2, None),
        (11.67, 0.85, 1.8467),
        (6.53, 1.0, None),  # 20
        (11.54, 2.5, 1.5407),
        (28.46, 8.0, None),
        (0.0, 5.5, 1.5163),
        (0.0, d24, None),  # 24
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
