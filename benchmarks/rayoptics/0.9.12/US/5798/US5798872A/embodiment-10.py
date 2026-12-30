"""Zoom lens, 12 elements, 4.8 to 14.4 mm, f/2.8 to 4.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.24  # no value depends on it

POSITIONS = {  # d2, d7, d10, d16, d24
    1: (1.39433, 10.65401, 9.16699, 1.11173, -0.0001456539),
    2: (7.48045, 4.56789, 6.29425, 3.98447, -0.0003707339),
    3: (10.04622, 2.00212, 1.5, 8.77872, -0.001363599),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (0.0, -0.00045208, -1.4652e-06, -1.0836e-08),
}  # fmt: skip


def rows(d2, d7, d10, d16, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (29.7134, 3.0, 1.51633),  # 1
        (-687.1405, d2, None),
        (20.4521, 1.0, 1.7725),
        (6.2487, 4.1029, None),
        (-12.5841, 1.0, 1.48749),  # 5
        (11.4821, 1.8, 1.84666),
        (24.9471, d7, None),
        (0.0, 1.0, None),
        (21.612, 1.5, 1.51633),
        (79.6944, d10, None),  # 10
        (8.9316, 2.9722, 1.6968),
        (70.0748, 0.7855, None),
        (-30.9127, 1.0, 1.84666),
        (16.6505, 0.5284, None),
        (21.2083, 3.0, 1.713),  # 15
        (-11.0045, d16, None),
        (0.0, 4.0, 1.51633),
        (0.0, 1.0, None),
        (0.0, 2.1, 1.51633),
        (0.0, 4.22, 1.617),  # 20
        (0.0, 1.0, None),
        (0.0, 0.8, 1.51633),
        (0.0, 2.5653, None),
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
