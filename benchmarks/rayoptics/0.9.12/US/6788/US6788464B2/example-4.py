"""Zoom lens, 16 elements, 28.93 to 101.47 mm, f/4.16 to 5.39. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d19, d24, d30
    1: (2.33, 14.86, 0.81, 9.0, 38.132185),
    2: (9.44, 7.81, 5.22, 4.59, 51.593509),
    3: (26.94, 1.61, 7.85, 1.96, 53.790415),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    26: (0.0, 1.10031e-05, 1.14575e-08, 2.70859e-10, -7.37022e-13),
}  # fmt: skip


def rows(d5, d13, d19, d24, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (158.101, 1.5, 1.84666),  # 1
        (64.957, 6.85, 1.622992),
        (-475.558, 0.2, None),
        (39.273, 5.36, 1.712995),
        (103.251, d5, None),  # 5
        (82.467, 1.2, 1.834),
        (13.021, 4.71, None),
        (-49.608, 1.1, 1.804),
        (48.465, 0.19, None),
        (23.685, 3.23, 1.84666),  # 10
        (-51.132, 0.46, None),
        (-29.985, 1.0, 1.772499),
        (169.279, d13, None),
        (0.0, 0.39, None),
        (27.398, 1.0, 1.84666),  # 15
        (14.452, 4.17, 1.603112),
        (-205.716, 0.15, None),
        (49.888, 2.0, 1.603112),
        (-472.421, d19, None),
        (30.321, 1.66, 1.749497),  # 20
        (71.212, 1.81, None),
        (-54.125, 2.57, 1.805181),
        (-13.933, 1.0, 1.72342),
        (57.841, d24, None),
        (182.745, 4.0, 1.583126),  # 25
        (-37.682, 0.15, None),
        (74.586, 6.45, 1.518229),
        (-19.824, 1.26, None),
        (-18.922, 1.4, 1.805181),
        (-107.252, d30, None),  # 30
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
