"""Zoom projection lens, 10 elements, 28.9 to 86.9 mm, f/3.85 to 5.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d15, d19
    1: (34.65, 2.02, 14.16, 38.807978),
    2: (12.8, 7.15, 9.04, 12.91),
    3: (1.1, 12.82, 3.37, 36.87),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (0.0, 1.84446e-05, 2.19637e-08, 3.96874e-10, -2.3901e-12),
}  # fmt: skip


def rows(d6, d11, d15, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (39.739, 1.8, 1.622992),  # 1
        (18.639, 9.45, None),
        (-87.988, 1.6, 1.603112),
        (41.058, 0.15, None),
        (28.801, 2.7, 1.84666),  # 5
        (51.498, d6, None),
        (53.227, 1.95, 1.670029),
        (-205.057, 0.15, None),
        (26.663, 1.0, 1.84666),
        (15.329, 5.16, 1.603112),  # 10
        (-107.661, d11, None),
        (0.0, 1.83, None),
        (-65.51, 0.8, 1.639799),
        (13.483, 2.73, 1.761821),
        (41.372, d15, None),  # 15
        (-133.8, 1.0, 1.58306),
        (-407.135, 0.34, None),
        (-191.639, 2.39, 1.48749),
        (-29.551, d19, None),  # 19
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
