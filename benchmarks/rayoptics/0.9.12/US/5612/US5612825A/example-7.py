"""Zoom lens, 10 elements, 1 to 9.45 mm, f/1.6 to 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d20
    1: (0.12, 3.18, 1.46, 0.9783071),
    2: (1.07, 2.23, 1.08, 1.358232),
    3: (3.08, 0.22, 1.46, 0.9891472),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (-0.0685483, 0.00257805, -0.00289291, -0.085915),
    12: (-0.128282, -0.0178597, 0.000398701, -0.000187841),
}  # fmt: skip


def rows(d5, d10, d13, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (8.2974, 0.1538, 1.80518),  # 1
        (3.5793, 0.7538, 1.51633),
        (-9.9405, 0.0308, None),
        (2.8066, 0.3385, 1.7432),
        (5.0462, d5, None),  # 5
        (2.3885, 0.0769, 1.883),
        (0.9753, 0.5615, None),
        (-1.2635, 0.0769, 1.60311),
        (1.4569, 0.3231, 1.84666),
        (65.626, d10, None),  # 10
        (0.0, 0.22, None),
        (2.8885, 0.5077, 1.58313),
        (-5.4355, d13, None),
        (4.9507, 0.1077, 1.84666),
        (1.7484, 0.5385, 1.48749),  # 15
        (-6.2998, 0.0308, None),
        (4.3446, 0.3077, 1.48749),
        (-4.6929, 0.7692, None),
        (0.0, 0.7692, 1.51633),
        (0.0, d20, None),  # 20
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
