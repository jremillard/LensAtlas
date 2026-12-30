"""Zoom lens, 18 elements, 31.892 to 175.997 mm, f/4.65 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d18, d24, d34, d36
    1: (1.0, 16.589, 10.129, 8.566, 2.528, 43.555709),
    2: (15.613, 11.257, 5.127, 4.877, 25.485, 43.535),
    3: (36.695, 3.328, 1.0, 1.0, 42.936, 43.452094),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    23: (0.0, 1.1729e-06, 1.1747e-08, -1.6977e-11, 1.4873e-13),
    33: (0.0, -3.2803e-05, -5.3269e-08, 5.6441e-11, -8.9374e-13),
}  # fmt: skip


def rows(d6, d14, d18, d24, d34, d36):
    """Surfaces 1 to 36: radius (0 is flat), thickness, index."""
    return [
        (139.4464, 1.1, 1.84666),  # 1
        (71.0297, 0.499, None),
        (79.1678, 5.35, 1.713),
        (3854.6637, 0.1, None),
        (50.5349, 6.047, 1.497),  # 5
        (368.8916, d6, None),
        (356.1937, 1.2902, 1.863),
        (29.732, 5.2483, None),
        (-5468.0326, 1.1, 1.83481),
        (30.3343, 0.7968, None),  # 10
        (31.9487, 4.0985, 1.84666),
        (-57.5965, 0.1, None),
        (-58.1871, 1.1, 1.795),
        (55.4327, d14, None),
        (-35.6623, 1.1, 1.589),  # 15
        (35.3865, 2.1384, 1.80518),
        (223.1328, 1.1987, None),
        (0.0, d18, None),
        (34.9258, 3.2386, 1.67),
        (-182.3108, 0.1, None),  # 20
        (34.2885, 4.4268, 1.497),
        (-54.7287, 0.8321, None),
        (-32.9104, 1.1, 1.84666),
        (-2086.8023, d24, None),
        (29.2024, 4.9008, 1.54072),  # 25
        (-70.6983, 0.15, None),
        (30.6175, 1.1, 1.816),
        (16.8807, 0.1, None),
        (17.1947, 3.503, 1.497),
        (41.2628, 0.55, None),  # 30
        (49.8084, 1.9083, 1.74),
        (102.3344, 1.0692, None),
        (-456.1546, 1.1, 1.7432),
        (40.3305, d34, None),
        (30.6137, 1.2716, 1.497),  # 35
        (31.8695, d36, None),  # 36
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
