"""Eyepiece of a camera viewfinder with eyesight correction, 56.6 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d1, d3, d5
    1: (22.4, 5.5, 1.0),
    2: (24.4, 3.47, 3.03),
    3: (27.0, 1.0, 5.5),
}

ASPHERES = {  # surface: K, A6, A8, A10
    4: (-1.0829, -2.2709e-09, 1.8827e-12, -6.6435e-14),
    5: (-0.6835, 1.1641e-08, -1.5352e-11, -1.3092e-13),
}  # fmt: skip


def rows(d1, d3, d5):
    """Surfaces 1 to 9: radius (0 is flat), thickness, index."""
    return [
        (0.0, d1, None),  # 1
        (-18.9993, 6.8, 1.834),
        (-39.4528, d3, None),
        (31.2846, 8.0, 1.52444),
        (-18.7913, d5, None),  # 5
        (-69.966, 2.4, 1.80809),
        (180.0478, 0.8, None),
        (0.0, 90.9857, 1.695),
        (0.0, 3.8067, None),  # 9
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
                coefs=[0.0, 0.0, *terms],  # starts with r^2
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
