"""Zoom lens, 6 elements, 82 to 158 mm, f/4.6 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d13
    1: (4.544, 15.937, 29.008141),
    2: (22.677, 6.779, 44.516281),
    3: (28.662, 1.0, 64.220052),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 6.9127e-09, -5.6365e-10, 1.1704e-12, 1.9276e-14, -6.8161e-17),
    5: (0.0, -5.2915e-05, 2.1093e-07, -1.6873e-08, 3.1014e-10, -2.3164e-12),
    10: (0.0, -2.0483e-05, 9.6091e-08, 1.156e-08, -2.1519e-10, 2.1269e-12),
    13: (0.0, -5.3625e-05, 6.7444e-07, -1.6134e-08, 3.6475e-10, -2.6644e-12),
}  # fmt: skip


def rows(d4, d9, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (32.41, 10.0, 1.6223),  # 1
        (-361.92, 6.7, None),
        (-113.705, 1.44, 1.84666),
        (107.861, d4, None),
        (-30.717, 1.2, 1.80741),  # 5
        (-271.463, 4.9, None),
        (-181.809, 2.67, 1.6228),
        (-15.642, 0.5, None),
        (0.0, d9, None),
        (176.488, 1.97, 1.75),  # 10
        (-22.454, 0.53, None),
        (-17.238, 0.85, 1.85),
        (62.248, d13, None),  # 13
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
