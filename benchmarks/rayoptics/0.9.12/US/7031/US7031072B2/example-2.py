"""Zoom lens, 11 elements, 4.61 to 44.51 mm, f/1.85 to 2.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.23  # no value depends on it

POSITIONS = {  # d5, d11, d18, d21
    1: (0.56, 14.9, 4.33, 7.189626),
    2: (11.28, 4.18, 1.66, 9.865141),
    3: (14.85, 0.61, 5.87, 5.666351),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-0.78438, -4.8127e-05, -2.0478e-06, 1.5028e-07, -3.2194e-09),
}  # fmt: skip


def rows(d5, d11, d18, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (40.91, 1.2, 1.84666),  # 1
        (19.635, 4.55, 1.6968),
        (-1873.266, 0.17, None),
        (17.371, 2.84, 1.6968),
        (46.27, d5, None),  # 5
        (38.944, 0.7, 1.83481),
        (5.932, 1.86, None),
        (-15.61, 0.7, 1.7725),
        (9.951, 1.6, None),
        (13.551, 1.2, 1.92286),  # 10
        (72.871, d11, None),
        (7.926, 2.43, 1.58313),
        (-137.153, 1.1, None),
        (0.0, 1.78, None),
        (16.99, 0.7, 1.84666),  # 15
        (7.211, 0.42, None),
        (13.538, 1.45, 1.60311),
        (-50.098, d18, None),
        (11.466, 2.25, 1.6968),
        (-11.466, 0.5, 1.80518),  # 20
        (-67.24, d21, None),  # 21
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
