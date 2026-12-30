"""Zoom lens, 2 elements, 39.3 to 68.2 mm, f/4.1 to 7.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4
    1: (21.499, 12.120889),
    2: (12.608, 31.397719),
    3: (5.855, 56.775208),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (1.5236, -0.00013828, -7.8691e-07, -6.4135e-08, 3.8756e-10, 2.1312e-12),
    2: (0.5669, 4.7838e-05, -4.171e-07, -4.0966e-09, 4.0273e-12, 2.179e-12),
    3: (1.8727, 4.211e-05, -4.0939e-07, 3.0581e-09, -4.4886e-11, 1.6107e-13),
    4: (5.4106, 1.5045e-05, 2.1081e-07, -3.471e-09, 1.113e-11, -9.1588e-15),
}  # fmt: skip


def rows(d2, d4):
    """Surfaces 1 to 4: radius (0 is flat), thickness, index."""
    return [
        (-45.475, 8.263, 1.4931),  # 1
        (-12.028, d2, None),
        (-40.542, 2.995, 1.60565),
        (101.485, d4, None),  # 4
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
