"""Zoom lens, 6 elements, 29.01 to 54.35 mm, f/3.9 to 7.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d12
    1: (8.89, 8.499486),
    2: (4.99, 17.97757),
    3: (1.13, 35.54829),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 0.000182161, 3.32441e-06, -8.47425e-08, 3.25524e-09),
    10: (0.0, -4.4453e-05, -1.01111e-07, -2.26853e-09, -3.98911e-12),
}  # fmt: skip


def rows(d8, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (21.577, 1.8, 1.58313),  # 1
        (30.93, 1.2, None),
        (45.831, 1.3, 1.65844),
        (14.709, 1.82, None),
        (0.0, 2.0, None),  # 5
        (35.155, 1.0, 1.84666),
        (18.928, 3.88, 1.60311),
        (-11.289, d8, None),
        (-40.105, 2.58, 1.64769),
        (-20.879, 4.43, None),  # 10
        (-10.617, 1.2, 1.713),
        (-156.476, d12, None),  # 12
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
