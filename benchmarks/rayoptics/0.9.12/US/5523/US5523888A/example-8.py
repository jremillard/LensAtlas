"""Zoom lens, 13 elements, 28.84 to 83.43 mm, f/3.9 to 7.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d19, d23
    1: (6.25, 2.0, 13.44, 8.096884),
    2: (4.19, 11.1, 5.82, 24.3441),
    3: (1.05, 22.35, 0.89, 42.88359),
}

ASPHERES = {  # surface: K, A4, A6, A8
    19: (-0.3678, 1.757e-05, 1.288e-08, -6.733e-10),
    22: (0.04715, 1.556e-05, 5.971e-08, 5.147e-10),
}  # fmt: skip


def rows(d5, d10, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (-90.17, 1.3, 1.7725),  # 1
        (32.23, 2.51, None),
        (51.37, 1.2, 1.713),
        (25.57, 2.8, 1.80518),
        (83.16, d5, None),  # 5
        (32.7, 0.9, 1.84666),
        (17.75, 2.8, 1.48749),
        (98.57, 0.3, None),
        (30.46, 3.0, 1.618),
        (-45.64, d10, None),  # 10
        (0.0, 1.2, None),
        (-17.6, 0.85, 1.64769),
        (-63.35, 1.92, None),
        (-107.89, 0.8, 1.48749),
        (35.6, 2.68, 1.84666),  # 15
        (-46.75, 3.85, None),
        (46.78, 1.1, 1.84666),
        (14.03, 5.6, 1.58313),
        (-23.66, d19, None),
        (-29.25, 3.6, 1.84666),  # 20
        (-17.86, 2.81, None),
        (-14.82, 1.3, 1.8061),
        (183.33, d23, None),  # 23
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
