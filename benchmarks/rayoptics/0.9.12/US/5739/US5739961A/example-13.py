"""Zoom lens, 10 elements, 1 to 11.35 mm, f/1.85 to 2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d12, d15, d22
    1: (0.16, 3.66, 1.86, 0.8843256),
    2: (2.66, 0.53, 0.57, 2.819687),
    3: (3.73, 0.24, 1.5, 1.124833),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (8.7e-09, -0.0125039, -0.000233316, 3.74479e-05, -4.44092e-07),
}  # fmt: skip


def rows(d6, d12, d15, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (7.963, 0.24, 1.84666),  # 1
        (4.124, 0.26, None),
        (7.495, 0.54, 1.6968),
        (46.556, 0.04, None),
        (3.721, 0.92, 1.6968),  # 5
        (1061.444, d6, None),
        (28.012, 0.16, 1.7725),
        (1.114, 0.51, None),
        (-2.986, 0.14, 1.72),
        (2.561, 0.2, None),  # 10
        (2.656, 0.49, 1.84666),
        (25.461, d12, None),
        (0.0, 0.31, None),
        (5.414, 0.71, 1.58313),
        (-3.525, d15, None),  # 15
        (7.565, 0.16, 1.84666),
        (2.247, 0.69, 1.51633),
        (-4.794, 0.2, None),
        (-179.888, 0.39, 1.51633),
        (-4.091, 1.02, None),  # 20
        (0.0, 1.02, 1.51633),
        (0.0, d22, None),  # 22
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
