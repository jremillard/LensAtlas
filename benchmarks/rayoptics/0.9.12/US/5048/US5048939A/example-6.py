"""Zoom lens, 11 elements, 8.8 to 48.4 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.44  # no value depends on it

POSITIONS = {  # d5, d10, d12, d15, d21, d23
    1: (0.54, 15.93, 5.34, 3.14, 15.02, 0.8290143),
    2: (10.28, 5.25, 6.28, 3.08, 15.08, 0.8300502),
    3: (18.19, 2.62, 1.0, 2.58, 15.58, 0.8317449),
    4: (0.54, 15.93, 5.34, 3.12, 15.04, 0.8291674),
    5: (10.28, 5.25, 6.28, 2.99, 15.17, 0.8263129),
    6: (18.19, 2.62, 1.0, 2.02, 16.14, 0.8642257),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-7.6074, -4.3604e-05, -1.8207e-07, -6.3223e-10, -3.1962e-11),
    21: (-0.2864, 1.4695e-05, -2.6289e-07, -4.7793e-09, -1.8961e-11),
}  # fmt: skip


def rows(d5, d10, d12, d15, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (56.46, 0.9, 1.8467),  # 1
        (30.6, 5.58, 1.5891),
        (-98.75, 0.2, None),
        (24.64, 3.18, 1.5891),
        (56.26, d5, None),  # 5
        (23.28, 0.85, 1.7432),
        (9.96, 3.37, None),
        (-15.56, 0.85, 1.7432),
        (11.6, 2.57, 1.8467),
        (365.5, d10, None),  # 10
        (-16.61, 0.85, 1.7352),
        (-79.36, d12, None),
        (22.45, 2.99, 1.5891),
        (-30.13, 0.8, None),
        (0.0, d15, None),  # 15
        (18.13, 3.76, 1.713),
        (-64.9, 0.2, None),
        (133.9, 0.85, 1.8052),
        (11.65, 1.43, None),
        (23.02, 3.95, 1.5891),  # 20
        (-16.83, d21, None),
        (0.0, 2.76, 1.5231),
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
