"""Projection zoom lens, 9 elements, 14.37 to 17.24 mm, f/1.58 to 1.72. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.71  # no value depends on it

POSITIONS = {  # d2, d6, d8, d14
    1: (8.65, 10.84, 11.76, 1.0),
    2: (8.43, 6.11, 13.35, 4.23),
    3: (8.79, 1.5, 14.25, 7.85),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, -6.7668e-06, 0.0, 0.0, 0.0),
    4: (0.0, -4.3652e-05, -3.1832e-08, 7.5513e-11, -3.7611e-13),
    15: (0.0, -1.2688e-05, 0.0, 0.0, 0.0),
    16: (-1.0, 7.7793e-06, 5.4567e-09, 2.3541e-11, 0.0),
}  # fmt: skip


def rows(d2, d6, d8, d14):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (1579.866, 1.5, 1.51633),  # 1
        (18.369, d2, None),
        (126.692, 2.0, 1.53116),
        (21.315, 5.34, None),
        (135.807, 4.5, 1.80518),  # 5
        (-70.941, d6, None),
        (29.531, 5.6, 1.51633),
        (-102.428, d8, None),
        (0.0, 4.8, None),
        (-16.75, 8.0, 1.72825),  # 10
        (43.545, 8.0, 1.51633),
        (-24.464, 0.16, None),
        (47.483, 5.6, 1.51633),
        (-47.483, d14, None),
        (-2821.897, 3.4, 1.53116),  # 15
        (-40.786, 2.5, None),
        (-36.443, 4.0, 1.51633),
        (-24.428, 6.0, None),
        (0.0, 25.75, 1.5168),
        (0.0, 3.35, None),  # 20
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
