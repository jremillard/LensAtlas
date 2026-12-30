"""Zoom lens, 5 elements, 7.2 to 20.9 mm, f/3.68 to 5.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.36  # no value depends on it

POSITIONS = {  # d4, d11, d13
    1: (21.334, 3.0, 9.50353),
    2: (10.099, 8.582, 9.504796),
    3: (3.5, 18.083, 9.496181),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 0.00010114, 1.1364e-06, 9.4656e-09, -4.1171e-10, 2.8296e-12),
    8: (0.0, -0.00049107, -7.1753e-06, -1.9145e-07, -5.3207e-10, -1.4842e-12),
}  # fmt: skip


def rows(d4, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (59.731, 1.614, 1.76743),  # 1
        (6.153, 2.888, None),
        (8.373, 2.279, 1.80518),
        (11.498, d4, None),
        (0.0, 1.5, None),  # 5
        (7.178, 3.17, 1.48749),
        (-53.943, 2.203, None),
        (-63.188, 2.041, 1.84506),
        (27.663, 1.109, None),
        (94.851, 2.229, 1.51823),  # 10
        (-14.7, d11, None),
        (0.0, 4.0, 1.5168),
        (0.0, d13, None),  # 13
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
