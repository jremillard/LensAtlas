"""Zoom lens, 5 elements, 5.95 to 17.1 mm, f/3.05 to 5.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d9
    1: (13.06, 8.41),
    2: (6.02, 12.17),
    3: (1.87, 18.56),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.616, 4.19816e-05, 3.00998e-06, -5.10775e-07, 1.2572e-08),
    6: (-1.054, 0.000511035, 5.9852e-05, -7.4693e-06, 4.30043e-07),
    9: (-3.568, 0.00101719, 0.00029817, -5.10422e-05, 5.07257e-06),
}  # fmt: skip


def rows(d4, d9):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (37.425, 1.2, 1.8061),  # 1
        (4.34, 2.33, None),
        (8.271, 1.62, 1.84666),
        (16.244, d4, None),
        (0.0, -0.69, None),  # 5
        (4.921, 3.18, 1.58313),
        (7.888, 1.19, 1.84666),
        (4.0, 2.21, 1.51633),
        (-18.22, d9, None),
        (0.0, 1.4, 1.51633),  # 10
        (0.0, 1.23, None),  # 11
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
