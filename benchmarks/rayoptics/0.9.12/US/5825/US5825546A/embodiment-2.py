"""Telephoto lens, 15 elements, 180 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d5, d8, d14, d25
    1: (1e10, 6.0667, 4.8434, 40.3395, 65.998281),
    2: (432.1672, 12.8395, 16.1314, 29.0515, 65.998505),
    3: (245.0062, 6.0639, 33.4778, 11.7051, 65.999018),
}


def rows(d5, d8, d14, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (183.237, 2.25, 1.80384),  # 1
        (77.198, 6.2, 1.49782),
        (-185.599, 0.3, None),
        (63.926, 5.4, 1.49782),
        (414.66, d5, None),  # 5
        (70.897, 2.25, 1.79631),
        (35.866, 7.9, 1.60311),
        (428.039, d8, None),
        (194.013, 1.8, 1.6228),
        (28.238, 4.4, 1.80384),  # 10
        (56.085, 3.35, None),
        (-94.012, 3.6, 1.80518),
        (-52.47, 1.8, 1.62041),
        (45.324, d14, None),
        (-298.17, 1.8, 1.6727),  # 15
        (55.8, 4.95, 1.6172),
        (-48.381, 8.8, None),
        (110.751, 4.0, 1.6175),
        (-104.762, 1.1, None),
        (-98.59, 2.0, 1.6175),  # 20
        (170.315, 18.91, None),
        (-62.962, 2.25, 1.80454),
        (509.9, 1.1, None),
        (109.909, 4.1, 1.54814),
        (-91.101, d25, None),  # 25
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
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
