"""Zoom lens, 7 elements, 1 to 7.63 mm, f/2.05 to 2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d8, d11, d17
    1: (0.24, 2.94, 1.14, 1.010223),
    2: (1.96, 1.22, 0.61, 1.547545),
    3: (2.97, 0.21, 1.26, 0.8958472),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (1.08935, 0.00390611, -0.00071026, 0.000206592),
    5: (0.0, 0.0898408, 0.140631, -0.187998),
    6: (-1.55509, 0.0793396, 0.352572, -0.522655),
    10: (0.0, -0.0266532, 0.00672653, -0.0135897),
    15: (0.0, 0.0016845, 0.00687675, -0.074739),
}  # fmt: skip


def rows(d4, d8, d11, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (3.0209, 0.1538, 1.80518),  # 1
        (2.0522, 0.0769, None),
        (2.0963, 0.8154, 1.60311),
        (-14.4798, d4, None),
        (-1.9074, 0.0923, 1.804),  # 5
        (0.8145, 0.2846, None),
        (1.8666, 0.2615, 1.84666),
        (15.3846, d8, None),
        (0.0, 0.18, None),
        (1.9565, 0.4154, 1.58913),  # 10
        (-35.8587, d11, None),
        (2.553, 0.0923, 1.84666),
        (1.1709, 0.0431, None),
        (1.3388, 0.5385, 1.60311),
        (-2.9259, 0.6154, None),  # 15
        (0.0, 0.8615, 1.51633),
        (0.0, d17, None),  # 17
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
