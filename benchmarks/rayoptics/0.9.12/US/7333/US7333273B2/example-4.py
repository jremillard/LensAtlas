"""Zoom lens, 12 elements, 18.5 to 53.4 mm, f/3.6 to 5.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.93  # no value depends on it

POSITIONS = {  # d7, d12, d16, d21
    1: (32.3039, 1.9177, 9.463, 38.49944),
    2: (8.9287, 6.5244, 4.8668, 51.32407),
    3: (1.1, 9.7501, 1.6219, 66.49945),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 8.2214e-06, 3.3536e-09, -2.5614e-11, 4.9192e-14),
}  # fmt: skip


def rows(d7, d12, d16, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (95.7286, 1.0, 1.51742),  # 1
        (19.5918, 0.15, 1.55389),
        (17.4913, 7.4525, None),
        (-132.5935, 1.0, 1.51823),
        (29.4829, 5.7549, None),  # 5
        (41.3914, 2.5, 1.76182),
        (106.6932, d7, None),
        (75.4871, 2.5, 1.51742),
        (-40.2097, 0.1, None),
        (19.4944, 3.5, 1.51823),  # 10
        (-35.2115, 1.0, 1.74077),
        (110.7457, d12, None),
        (0.0, 2.4103, None),
        (-44.074, 3.0, 1.80518),
        (-14.3817, 1.0, 1.7725),  # 15
        (42.8437, d16, None),
        (-142.553, 2.7062, 1.51742),
        (-18.5433, 0.1, None),
        (58.6387, 4.5744, 1.51823),
        (-15.5034, 1.0, 1.80518),  # 20
        (-51.5403, d21, None),  # 21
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
