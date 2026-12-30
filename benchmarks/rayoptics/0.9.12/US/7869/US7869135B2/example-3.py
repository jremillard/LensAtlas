"""Zoom lens, 9 elements, 18.6 to 53.18 mm, f/3.65 to 5.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.93  # no value depends on it

POSITIONS = {  # d6, d15, d16, d20
    1: (34.55, 0.0, 1.8, 34.676282),
    2: (12.64, 6.5, 5.67, 34.679728),
    3: (1.39, 16.04, 11.35, 34.700077),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -7.12756e-06, -8.14594e-08, 8.25107e-10, -1.72829e-12),
    4: (0.0, -3.08638e-05, -1.98356e-07, 1.37381e-09, -5.19629e-12),
}  # fmt: skip


def rows(d6, d15, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (30.689, 1.5, 1.712995),  # 1
        (14.816, 7.04, None),
        (65.774, 2.0, 1.6),
        (16.529, 3.19, None),
        (20.857, 3.3, 1.84666),  # 5
        (34.676, d6, None),
        (38.803, 2.3, 1.517417),
        (-76.071, 0.8, None),
        (0.0, 0.69, None),
        (17.832, 3.0, 1.571351),  # 10
        (-235.971, 0.42, None),
        (-43.579, 6.95, 1.717362),
        (16.69, 0.76, None),
        (31.649, 2.6, 1.568832),
        (-22.518, d15, None),  # 15
        (0.0, d16, None),
        (-27.137, 1.0, 1.603112),
        (38.796, 0.5, None),
        (168.825, 3.3, 1.622992),
        (-22.295, d20, None),  # 20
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
