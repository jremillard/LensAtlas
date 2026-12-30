"""Zoom lens for a video camera, 8 elements, 9 to 54 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.45  # no value depends on it

POSITIONS = {  # d5, d7, d9, d16
    1: (3.0, 7.266, 33.059, 22.5374),
    2: (25.036, 8.857, 9.433, 22.5371),
    3: (38.414, 4.229, 0.682, 22.5374),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, -0.00013166, 1.0206e-06, 1.2415e-08, 0.0, 0.0),
    8: (0.0, -5.4128e-06, 3.9408e-07, -4.1593e-09, 0.0, 0.0),
    14: (0.0, 0.0, 0.0, -5.8492e-09, -7.8526e-11, 1.412e-14),
    16: (0.0, 0.00018651, -2.5411e-07, 1.3602e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d7, d9, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (187.9673, 2.0, 1.80518),  # 1
        (56.1581, 8.4998, 1.60311),
        (-206.9799, 0.0977, None),
        (40.1616, 4.7997, 1.70154),
        (125.0393, d5, None),  # 5
        (-20.8817, 0.9985, 1.883),
        (16.3829, d7, None),
        (-38.7876, 1.5015, 1.84666),
        (-18.1358, d9, None),
        (0.0, 0.3367, None),  # 10
        (23.8418, 2.2628, 1.7495),
        (276.6017, 3.6459, None),
        (-12.9267, 1.0011, 1.84666),
        (-117.0323, 0.5699, None),
        (20.4595, 5.4, 1.60311),  # 15
        (-11.4005, d16, None),  # 16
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
