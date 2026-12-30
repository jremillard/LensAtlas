"""Zoom lens for an instant camera, 84-217 mm, F/10. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d13, d15
    1: (53.567, 1.821, 149.913),
    2: (28.675, 5.277, 149.904),
    3: (7.83, 11.616, 149.941),
    4: (0.166, 16.011, 150.033),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    8: (0.0, -4.396e-06, 8.558e-09, -5.7343e-11, 3.9639e-14, 3.7415e-16, -6.1515e-19),
    12: (-1.0, -1.2049e-05, -2.2237e-08, 1.5713e-10, -6.1636e-13, -8.1341e-15, 4.1693e-17),
}  # fmt: skip


def rows(d8, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (40.5401, 2.0, 1.69401),  # 1
        (23.355, 8.45088, None),
        (367.7721, 2.0, 1.59142),
        (139.7349, 0.0133, None),
        (104.7151, 4.33358, 1.812),  # 5
        (3313.9972, 1.61359, None),
        (-88.4707, 1.0, 1.49354),
        (87.0517, d8, None),
        (23.8377, 9.0, 1.48914),
        (-27.7117, 1.0, 1.818),  # 10
        (-45.3598, 0.0, None),
        (57.3203, 3.0, 1.49354),
        (-179.9489, d13, None),
        (-109.1347, 1.20072, 1.466),
        (20.1359, d15, None),  # 15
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
