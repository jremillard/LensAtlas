"""Zoom lens, 8 elements, 40.1 to 5.3 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.26  # no value depends on it

POSITIONS = {  # d4, d8, d9, d17, d19
    1: (22.326, 1.4, 6.5, 1.7, 3.666222),
    2: (17.079, 6.647, 2.55, 5.65, 3.665247),
    3: (1.2, 22.526, 4.787, 3.413, 3.663425),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 0.00025769, 7.7574e-06, -6.8977e-08, 1.2665e-09),
    17: (0.0, 0.00037525, -4.8118e-07, 5.4868e-07, -2.0924e-08),
}  # fmt: skip


def rows(d4, d8, d9, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (23.534, 1.2, 1.8335),  # 1
        (15.626, 1.0, None),
        (17.029, 3.8, 1.7725),
        (1874.274, d4, None),
        (-54.392, 1.0, 1.7725),  # 5
        (5.933, 2.4, None),
        (16.783, 1.9, 1.8335),
        (35.373, d8, None),
        (0.0, d9, None),
        (13.814, 2.7, 1.7725),  # 10
        (-329.789, 0.1, None),
        (10.189, 2.7, 1.713),
        (17.118, 0.8, None),
        (-361.972, 1.1, 1.8335),
        (11.508, 0.9, None),  # 15
        (19.028, 2.4, 1.64),
        (-19.283, d17, None),
        (0.0, 4.84, 1.5168),
        (0.0, d19, None),  # 19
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
