"""Zoom lens, 11 elements, 11.03 to 21.4 mm, f/2.84 to 3.54. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.55  # no value depends on it

POSITIONS = {  # d10, d21, d24
    1: (25.00349, 29.39721, 0.053719),
    2: (9.69634, 38.08129, 0.054277),
    3: (1.12206, 47.54647, 0.026831),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.6654, -1.1724e-05, -4.9913e-08, -1.5401e-10, -2.0568e-12),
    12: (-1.0297, -5.4696e-06, 8.8924e-09, -7.514e-10, 4.6863e-12),
    19: (13.9303, -2.0674e-06, 1.1292e-07, 6.2119e-10, -2.9356e-12),
}  # fmt: skip


def rows(d10, d21, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (32.9626, 1.8, 1.788),  # 1
        (15.4644, 5.7694, None),
        (24.0647, 1.8, 1.8061),
        (11.4, 6.4527, None),
        (93.8265, 5.3657, 1.80518),  # 5
        (-70.6964, 2.3869, None),
        (-40.2675, 1.0, 1.8042),
        (44.729, 2.6883, None),
        (35.467, 3.0, 1.69895),
        (-338.3015, d10, None),  # 10
        (0.0, 1.0, None),
        (28.7903, 3.5478, 1.7433),
        (-37.5026, 3.5016, None),
        (-27.9954, 3.8932, 1.804),
        (11.7093, 5.55, 1.48749),  # 15
        (-153.6895, 0.1534, None),
        (19.293, 7.3037, 1.57135),
        (-18.9398, 0.1, None),
        (-43.5264, 0.9, 1.8061),
        (14.1195, 7.4898, 1.48749),  # 20
        (-19.0456, d21, None),
        (0.0, 4.8, 1.54),
        (0.0, 2.0, None),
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
