"""Zoom lens, 10 elements, 9.76 to 237.53 mm, f/1.85 to 4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.49  # no value depends on it

POSITIONS = {  # d5, d11, d16, d19
    1: (2.12, 60.96, 23.0, 15.69),
    2: (59.27, 3.81, 33.51, 5.18),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (-2.33784, 1.44539e-07, -2.77612e-09, 7.66332e-13),
}  # fmt: skip


def rows(d5, d11, d16, d19):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (142.326, 3.48, 1.84715),  # 1
        (63.356, 11.03, 1.69725),
        (-1869.373, 0.73, None),
        (58.101, 6.11, 1.77297),
        (133.007, d5, None),  # 5
        (62.038, 2.02, 1.8835),
        (18.143, 6.66, None),
        (-52.406, 1.83, 1.77297),
        (17.773, 3.63, None),
        (24.602, 3.86, 1.92337),  # 10
        (57.897, d11, None),
        (0.0, 4.03, None),
        (31.553, 10.25, 1.58355),
        (-60.766, 1.52, None),
        (42.526, 2.2, 1.84715),  # 15
        (25.2, d16, None),
        (49.578, 10.67, 1.65888),
        (-19.768, 1.83, 1.84715),
        (-40.816, d19, None),
        (0.0, 8.7, 1.51674),  # 20
        (0.0, 7.03, None),  # 21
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
print(json.dumps(out))
