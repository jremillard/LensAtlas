"""Zoom lens, 12 elements, 6.57 to 64.6 mm, f/3.61 to 5.67. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.33  # no value depends on it

POSITIONS = {  # d5, d11, d18, d20, d23, d25
    1: (0.7, 20.08, 1.5, 6.31, 5.88, 1.503926),
    2: (14.46, 3.81, 4.0, 3.94, 8.26, 1.507194),
    3: (19.3, 1.48, 1.5, 9.45, 2.74, 1.502043),
}

ASPHERES = {  # surface: K, A4, A6, A8
    14: (-128.214, -0.000160916, 1.45672e-05, -3.28183e-07),
    20: (-1.29868, 4.10305e-05, 1.05034e-06, -3.84822e-08),
}  # fmt: skip


def rows(d5, d11, d18, d20, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (33.754, 1.3, 1.805181),  # 1
        (21.303, 4.0, 1.496999),
        (-213.917, 0.1, None),
        (19.936, 2.4, 1.603112),
        (53.974, d5, None),  # 5
        (43.683, 0.7, 1.882997),
        (5.931, 2.91, None),
        (-30.281, 0.6, 1.696797),
        (19.484, 0.4, None),
        (10.996, 1.7, 1.92286),  # 10
        (28.689, d11, None),
        (0.0, 1.5, None),
        (10.406, 2.0, 1.6935),
        (-34.905, 3.21, None),
        (63.429, 0.6, 1.84666),  # 15
        (8.202, 0.18, None),
        (11.588, 2.1, 1.603112),
        (-16.225, d18, None),
        (-26.281, 1.0, 1.496999),
        (10.539, d20, None),  # 20
        (13.631, 2.9, 1.804),
        (-19.551, 0.6, 1.92286),
        (-51.178, d23, None),
        (0.0, 1.0, 1.51633),
        (0.0, d25, None),  # 25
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
