"""Zoom projection lens, 13 elements, 15.91 to 30.85 mm, f/2.29 to 3.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d2, d9, d21, d25
    1: (1.04, 25.4, 34.0, 0.4949159),
    2: (4.95, 9.19, 46.3, 0.4846634),
    3: (1.04, 1.07, 58.32, 0.4714431),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-4.49852, 4.5561e-05, -5.90755e-08, 9.8661e-10, -6.47252e-12, 2.53858e-14),
    9: (0.0, -7.62091e-06, -1.49971e-08, 3.40757e-11, -2.43114e-13, 0.0),
    16: (110.025, 3.28995e-05, 1.57008e-08, -1.83013e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d9, d21, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (172.425, 2.5, 1.5168),  # 1
        (-400.0, d2, None),
        (30.356, 2.0, 1.8042),
        (11.614, 6.22, None),
        (-29.103, 4.01, 1.717),  # 5
        (90.272, 7.16, 1.84666),
        (-25.517, 1.3, None),
        (-14.375, 8.41, 1.80486),
        (-29.753, d9, None),
        (27.399, 4.92, 1.497),  # 10
        (-208.679, 0.2, None),
        (44.904, 3.43, 1.497),
        (-399.439, 7.21, None),
        (-32.961, 1.0, 1.8042),
        (26.732, 4.06, 1.57135),  # 15
        (-175.346, 0.2, None),
        (37.737, 6.06, 1.48749),
        (-27.03, 0.2, None),
        (-399.943, 1.2, 1.8042),
        (22.482, 8.67, 1.48749),  # 20
        (-29.72, d21, None),
        (-100.0, 3.0, 1.7725),
        (-44.0, 0.63, None),
        (0.0, 3.0, 1.48745),
        (0.0, d25, None),  # 25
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
