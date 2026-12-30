"""Zoom lens, 16 elements, 17.55 to 53.4 mm, f/2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.88  # no value depends on it

POSITIONS = {  # d7, d15, d21, d28
    1: (39.3359, 1.35, 17.0734, 38.44768),
    2: (16.2369, 10.8592, 12.5106, 41.41228),
    3: (1.75, 22.2313, 5.5261, 54.91327),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (-1.0, -3.1938e-06, -4.9432e-09, 7.5106e-13, -1.3241e-14, -4.4693e-18),
    14: (0.0, 1e-08, 3.7525e-10, 1.0892e-12, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d15, d21, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (41.749, 2.0, 1.79952),  # 1
        (22.5226, 14.4873, None),
        (74.2071, 2.0, 1.796681),
        (38.7933, 8.0658, None),
        (-92.4063, 1.3, 1.56907),  # 5
        (58.4359, 3.736, 1.84666),
        (289.3259, d7, None),
        (180.6275, 4.2583, 1.6968),
        (-50.6496, 1.0, 1.84666),
        (-80.4575, 0.1, None),  # 10
        (41.9083, 1.0, 1.84666),
        (25.4611, 6.0, 1.48749),
        (157.3587, 4.484, None),
        (43.2622, 5.7575, 1.713),
        (-259.6633, d15, None),  # 15
        (0.0, 1.2, None),
        (128.9726, 4.3615, 1.84666),
        (-24.3308, 1.0, 1.804),
        (49.4407, 2.5995, None),
        (-31.3713, 1.0, 1.804),  # 20
        (115.9859, d21, None),
        (368.8076, 5.0, 1.49782),
        (-28.1873, 0.1, None),
        (159.2657, 2.7, 1.618),
        (-123.3241, 0.1, None),  # 25
        (65.0663, 5.7301, 1.49782),
        (-28.1289, 1.0, 1.84666),
        (-106.6177, d28, None),  # 28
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
