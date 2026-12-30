"""Zoom lens, 16 elements, 28.9 to 130.81 mm, f/3.6 to 5.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d7, d13, d14, d18, d21, d24, d30
    1: (1.0, 6.63, 10.87, 10.32, 0.8, 1.8, 12.58, 38.1329),
    2: (12.71, 9.38, 8.85, 2.5, 2.95, 5.43, 6.81, 49.01955),
    3: (29.68, 12.01, 1.68, 1.53, 3.9, 9.19, 2.1, 53.06571),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.99338e-06, 1.68526e-10, 0.0, 0.0),
    26: (0.0, 5.05093e-06, -2.17169e-10, 3.36024e-11, -1.9289e-13),
}  # fmt: skip


def rows(d5, d7, d13, d14, d18, d21, d24, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (125.66, 1.5, 1.84666),  # 1
        (63.983, 8.18, 1.622992),
        (-2908.494, 0.2, None),
        (45.133, 6.4, 1.712995),
        (111.631, d5, None),  # 5
        (158.004, 1.7, 1.772499),
        (24.066, d7, None),
        (-121.3, 1.1, 1.882997),
        (20.782, 2.83, None),
        (24.864, 3.76, 1.84666),  # 10
        (-67.923, 0.08, None),
        (-63.426, 1.0, 1.882997),
        (57.613, d13, None),
        (0.0, d14, None),
        (0.0, 0.39, None),  # 15
        (28.48, 1.0, 1.84666),
        (14.559, 5.2, 1.696797),
        (-43.893, d18, None),
        (28.417, 4.04, 1.51633),
        (-26.283, 1.0, 1.882997),  # 20
        (181.303, d21, None),
        (-59.195, 2.61, 1.84666),
        (-14.29, 1.0, 1.772499),
        (57.734, d24, None),
        (61.833, 6.37, 1.583126),  # 25
        (-29.255, 0.2, None),
        (92.873, 5.11, 1.570989),
        (-31.972, 2.07, None),
        (-23.212, 1.4, 1.84666),
        (4315.55, d30, None),  # 30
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
