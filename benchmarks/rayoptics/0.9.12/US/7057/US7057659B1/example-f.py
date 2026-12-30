"""Zoom lens, 7 elements, 9 to 27 mm, f/2.8 to 4.069. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.45  # no value depends on it

POSITIONS = {  # d2, d8, d9, d13, d15, d22
    1: (1.0, 20.474, 13.221, 6.416, 15.209, 1.98754),
    2: (13.349, 8.125, 9.796, 6.356, 18.694, 1.987528),
    3: (18.974, 2.5, 2.0, 7.516, 25.33, 1.987447),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, -7.8946e-05, 3.2441e-08, -1.609e-09, 1.6631e-11),
}  # fmt: skip


def rows(d2, d8, d9, d13, d15, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (44.5137, 4.4, 1.6968),  # 1
        (137.732, d2, None),
        (23.5602, 1.6, 1.6968),
        (12.0406, 5.7412, None),
        (-54.8255, 1.5, 1.56384),  # 5
        (13.6238, 3.8135, None),
        (16.0196, 2.2, 1.84666),
        (23.3091, d8, None),
        (0.0, d9, None),
        (31.13, 6.5179, 1.7725),  # 10
        (-15.0403, 0.1939, None),
        (-13.3787, 0.8893, 1.84666),
        (-65.057, d13, None),
        (-2370.3961, 4.3, 1.49241),
        (-14.2694, d15, None),  # 15
        (0.0, 1.14, 1.54771),
        (0.0, 0.81, 1.54771),
        (0.0, 1.0, None),
        (0.0, 1.0, 1.48749),
        (0.0, 1.0, None),  # 20
        (0.0, 0.8, 1.51823),
        (0.0, d22, None),  # 22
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
