"""Zoom lens, 9 elements, 39.18 to 111.77 mm, f/3.9 to 8.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d17
    1: (3.65, 16.2, 5.952552),
    2: (13.61, 7.26, 25.947134),
    3: (21.5, 1.09, 55.817657),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-0.538, 5.91e-06, -4.58e-08, 1.07e-09, -1.73e-11),
}  # fmt: skip


def rows(d4, d11, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (34.66, 1.4, 1.84666),  # 1
        (26.82, 0.7, None),
        (21.75, 2.4, 1.48749),
        (122.57, d4, None),
        (0.0, 1.6, None),  # 5
        (-15.65, 1.2, 1.48749),
        (-123.22, 7.38, 1.80518),
        (-31.96, 2.92, None),
        (34.05, 1.1, 1.84666),
        (15.62, 4.2, 1.58313),  # 10
        (-27.85, d11, None),
        (-31.89, 2.6, 1.84666),
        (-21.55, 0.15, None),
        (-34.99, 1.4, 1.713),
        (-365.81, 4.32, None),  # 15
        (-21.61, 1.7, 1.7432),
        (-129.8, d17, None),  # 17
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
