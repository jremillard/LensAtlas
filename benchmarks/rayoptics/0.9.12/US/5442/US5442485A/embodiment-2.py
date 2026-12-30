"""Zoom lens, 18 elements, 29.379 to 131.19 mm, f/4.65 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d18, d24, d34, d36
    1: (0.904, 17.919, 12.485, 4.254, 0.5, 40.09028),
    2: (12.947, 9.914, 5.589, 2.808, 23.35, 40.087975),
    3: (28.936, 4.254, 1.0, 1.0, 43.658, 40.083883),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    33: (0.0, -1.3504e-05, 5.3136e-10, 7.6594e-11, -5.5306e-13),
}  # fmt: skip


def rows(d6, d14, d18, d24, d34, d36):
    """Surfaces 1 to 36: radius (0 is flat), thickness, index."""
    return [
        (188.723, 1.1, 1.80518),  # 1
        (80.0883, 0.875, None),
        (82.0747, 6.77, 1.6583),
        (-324.0446, 0.12, None),
        (47.7426, 5.03, 1.497),  # 5
        (145.029, d6, None),
        (157.8783, 1.1, 1.834),
        (20.4671, 4.356, None),
        (386.5166, 1.1, 1.83481),
        (40.9515, 0.15, None),  # 10
        (29.4046, 3.85, 1.84666),
        (466.889, 0.626, None),
        (-123.6235, 1.1, 1.713),
        (76.4405, d14, None),
        (-18.9412, 1.1, 1.58267),  # 15
        (53.6212, 2.35, 1.80518),
        (-42.614, 1.65, None),
        (0.0, d18, None),
        (61.813, 3.09, 1.6516),
        (-160.6582, 0.12, None),  # 20
        (31.2118, 5.75, 1.51728),
        (-38.3783, 0.415, None),
        (-32.4559, 1.85, 1.80518),
        (1340.8548, d24, None),
        (35.0487, 4.6, 1.51823),  # 25
        (-53.95, 0.25, None),
        (36.9032, 1.25, 1.81554),
        (17.7022, 0.824, None),
        (22.7912, 4.0, 1.56873),
        (-581.2026, 0.75, None),  # 30
        (-97.2185, 5.6, 1.60342),
        (-22.0949, 0.25, None),
        (-22.4114, 1.35, 1.81554),
        (149.385, d34, None),
        (153.1605, 2.5, 1.84666),  # 35
        (199.7634, d36, None),  # 36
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
