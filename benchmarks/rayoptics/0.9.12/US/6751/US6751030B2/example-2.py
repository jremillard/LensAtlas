"""Zoom lens, 8 elements, 7.46 to 36.32 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.37  # no value depends on it

POSITIONS = {  # d2, d8, d14, d16, d18
    1: (1.0, 37.42, 6.73, 2.0, 5.374492),
    2: (10.93, 14.9, 10.17, 4.56, 5.372959),
    3: (20.76, 3.57, 22.87, 5.72, 5.377988),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.004853, -0.0001833, -2.283e-06, -3.066e-08),
    15: (2.087, -4.443e-05, -2.156e-08, -5.081e-09),
}  # fmt: skip


def rows(d2, d8, d14, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (33.88, 6.0, 1.51633),  # 1
        (-7025.879, d2, None),
        (54.832, 1.3, 1.804),
        (11.212, 5.93, None),
        (-72.278, 1.0, 1.7725),  # 5
        (28.966, 1.7, None),
        (22.856, 2.8, 1.84666),
        (103.245, d8, None),
        (0.0, 0.8, None),
        (9.193, 2.8, 1.6968),  # 10
        (224.107, 0.3, None),
        (12.293, 2.4, 1.6935),
        (26.68, 0.7, 1.84666),
        (6.69, d14, None),
        (20.006, 2.0, 1.8061),  # 15
        (594.211, d16, None),
        (0.0, 4.0, 1.51633),
        (0.0, d18, None),  # 18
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
