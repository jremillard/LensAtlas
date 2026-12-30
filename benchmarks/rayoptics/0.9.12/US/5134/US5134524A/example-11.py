"""Zoom lens, 10 elements, 1 to 5.56 mm, f/1.8 to 2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d21
    1: (0.09, 1.92, 1.38, 0.728816),
    2: (1.83, 0.86, 1.09, 1.011948),
    3: (2.85, 0.23, 1.42, 0.689875),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.04786, -0.02339, 0.02184),
}  # fmt: skip


def rows(d5, d10, d13, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (9.287, 0.139, 1.80518),  # 1
        (3.766, 0.494, 1.62299),
        (-20.115, 0.021, None),
        (3.115, 0.322, 1.60729),
        (8.904, d5, None),  # 5
        (2.421, 0.085, 1.7495),
        (0.803, 0.363, None),
        (-1.099, 0.085, 1.5231),
        (1.25, 0.247, 1.84666),
        (36.218, d10, None),  # 10
        (0.0, 0.1, None),
        (1.721, 0.3, 1.51633),
        (-5.571, d13, None),
        (84.072, 0.085, 1.84666),
        (1.91, 0.064, None),  # 15
        (2.633, 0.268, 1.60311),
        (-2.324, 0.016, None),
        (1.717, 0.257, 1.51633),
        (0.0, 0.537, None),
        (0.0, 0.644, 1.51633),  # 20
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
