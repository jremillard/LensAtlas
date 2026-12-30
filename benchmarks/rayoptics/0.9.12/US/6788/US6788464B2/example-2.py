"""Zoom lens, 16 elements, 29.01 to 101.49 mm, f/4.16 to 5.26. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d17, d23, d29
    1: (2.22, 13.3, 2.42, 8.38, 38.132132),
    2: (11.42, 7.55, 5.69, 5.11, 48.188558),
    3: (27.42, 1.07, 7.58, 3.22, 52.190636),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    25: (0.0, 4.07453e-06, -3.51279e-09, 2.17623e-10, -1.03456e-12),
}  # fmt: skip


def rows(d5, d13, d17, d23, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (110.043, 1.5, 1.84666),  # 1
        (54.731, 7.8, 1.622992),
        (1810.046, 0.2, None),
        (39.913, 6.02, 1.712995),
        (110.448, d5, None),  # 5
        (86.72, 1.2, 1.834),
        (12.155, 4.61, None),
        (-36.2, 1.1, 1.804),
        (34.257, 0.24, None),
        (23.588, 4.67, 1.84666),  # 10
        (-42.164, 0.5, None),
        (-24.466, 1.0, 1.772499),
        (-74.405, d13, None),
        (0.0, 0.39, None),
        (27.66, 1.0, 1.84666),  # 15
        (14.694, 3.45, 1.603112),
        (-37.267, d17, None),
        (22.808, 3.13, 1.517417),
        (-24.447, 1.0, 1.834807),
        (-1020.201, 1.81, None),  # 20
        (-58.858, 2.62, 1.84666),
        (-14.414, 1.0, 1.72342),
        (49.84, d23, None),
        (1498.357, 3.72, 1.583126),
        (-27.41, 0.16, None),  # 25
        (57.947, 5.67, 1.517417),
        (-23.52, 1.73, None),
        (-19.69, 1.4, 1.805181),
        (-142.394, d29, None),  # 29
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
