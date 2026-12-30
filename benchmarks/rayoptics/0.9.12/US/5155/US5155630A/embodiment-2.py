"""Video lens, 8 elements, 10.27 to 39 mm, f/1.94 to 1.64. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.51  # no value depends on it

POSITIONS = {  # d4, d8, d11, d14, d16
    1: (22.24, 2.6, 7.3, 5.0, 6.666238),
    2: (8.358, 16.483, 4.87, 7.43, 6.664942),
    3: (2.0, 22.84, 5.395, 6.905, 6.665031),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, -7.2502e-05, 8.8352e-07, -3.6552e-08),
    10: (0.0, -5.4744e-05, -5.1139e-07, 1.9014e-09),
}  # fmt: skip


def rows(d4, d8, d11, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (29.07, 1.5, 1.84666),  # 1
        (18.215, 1.3, None),
        (19.368, 4.4, 1.7725),
        (507.916, d4, None),
        (-166.667, 1.0, 1.7725),  # 5
        (8.621, 1.8, None),
        (10.914, 2.7, 1.84666),
        (15.534, d8, None),
        (0.0, 2.0, None),
        (-43.609, 2.5, 1.7725),  # 10
        (-22.664, d11, None),
        (30.009, 1.6, 1.84666),
        (12.306, 4.6, 1.713),
        (-20.635, d14, None),
        (0.0, 8.6, 1.5168),  # 15
        (0.0, d16, None),  # 16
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
