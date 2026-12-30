"""Zoom lens, 9 elements, 39.06 to 104.84 mm, f/3.9 to 8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d17
    1: (1.2, 14.66, 6.090976),
    2: (9.36, 6.83, 23.544056),
    3: (15.38, 1.14, 51.000018),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-0.122, 9.94e-06, -8e-09, 7.15e-10, -1.31e-11),
}  # fmt: skip


def rows(d4, d11, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (35.02, 1.5, 1.84666),  # 1
        (25.51, 1.0, None),
        (20.46, 2.5, 1.48749),
        (265.87, d4, None),
        (0.0, 2.0, None),  # 5
        (-16.1, 1.2, 1.48749),
        (-1040.16, 6.32, 1.80518),
        (-34.42, 3.39, None),
        (36.62, 1.1, 1.84666),
        (15.45, 4.8, 1.58313),  # 10
        (-25.96, d11, None),
        (-27.16, 2.6, 1.84666),
        (-19.14, 0.15, None),
        (-30.97, 1.4, 1.713),
        (-167.29, 4.67, None),  # 15
        (-18.94, 1.7, 1.7432),
        (-95.35, d17, None),  # 17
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
