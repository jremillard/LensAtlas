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
    1: (0.1, 1.91, 1.38, 0.72726),
    2: (1.84, 0.85, 1.1, 1.009945),
    3: (2.86, 0.23, 1.42, 0.682189),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.04769, -0.02347, 0.02179),
}  # fmt: skip


def rows(d5, d10, d13, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (8.927, 0.139, 1.80518),  # 1
        (3.812, 0.494, 1.60311),
        (-19.739, 0.021, None),
        (3.122, 0.322, 1.61271),
        (8.993, d5, None),  # 5
        (2.437, 0.086, 1.7495),
        (0.802, 0.36, None),
        (-1.098, 0.086, 1.53172),
        (1.25, 0.247, 1.84666),
        (113.103, d10, None),  # 10
        (0.0, 0.1, None),
        (1.721, 0.301, 1.51633),
        (-5.555, d13, None),
        (80.968, 0.086, 1.84666),
        (1.913, 0.064, None),  # 15
        (2.649, 0.268, 1.60311),
        (-2.328, 0.016, None),
        (1.712, 0.258, 1.51633),
        (0.0, 0.537, None),
        (0.0, 0.645, 1.51633),  # 20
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
