"""Zoom lens, 11 elements, 6.455 to 73 mm, f/2.8 to 4.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.32  # no value depends on it

POSITIONS = {  # d5, d11, d20, d22, d26
    1: (1.23769, 21.67699, 3.6186, 4.00252, 2.861962),
    2: (27.99785, 5.70034, 8.28437, 7.21263, 2.861765),
    3: (32.49664, 1.00001, 21.43279, 2.29346, 2.861433),
}

ASPHERES = {  # surface: K, A6, A8
    7: (-0.2675, -1.1162e-06, 1.2989e-08),
    13: (-2.3857, -8.1245e-07, 0.0),
}  # fmt: skip


def rows(d5, d11, d20, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (116.7912, 1.3, 1.90366),  # 1
        (40.1792, 4.3, 1.49782),
        (-124.5626, 0.1, None),
        (35.9872, 3.4, 1.748099),
        (218.7908, d5, None),  # 5
        (-403.5813, 1.0, 1.90265),
        (6.6834, 2.7, None),
        (-13.7593, 1.0, 1.90366),
        (-53.1667, 0.2, None),
        (24.0328, 2.0, 1.94595),  # 10
        (-42.1387, d11, None),
        (0.0, 0.5, None),
        (15.0414, 2.0, 1.58313),
        (-1734.2537, 0.1, None),
        (7.5312, 2.4, 1.49782),  # 15
        (-57.0133, 2.6, None),
        (-35.4875, 1.0, 2.00069),
        (7.1794, 1.0, None),
        (22.4575, 2.0, 1.85026),
        (-21.1426, d20, None),  # 20
        (12.5185, 1.7, 1.49782),
        (49.5554, d22, None),
        (0.0, 1.65, 1.51633),
        (0.0, 0.4, None),
        (0.0, 0.5, 1.51633),  # 25
        (0.0, d26, None),  # 26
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
