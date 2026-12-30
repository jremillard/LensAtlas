"""Telephoto lens, 14 elements, 180 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d5, d8, d14, d23
    1: (1e10, 6.0668, 4.7377, 40.4283, 66.736065),
    2: (432.2237, 12.838, 16.0231, 29.1429, 66.735988),
    3: (244.9444, 5.7795, 33.4718, 11.6942, 66.735856),
}


def rows(d5, d8, d14, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (183.237, 2.25, 1.80384),  # 1
        (77.198, 6.21, 1.49782),
        (-185.599, 0.27, None),
        (63.926, 5.4, 1.49782),
        (414.662, d5, None),  # 5
        (70.897, 2.25, 1.79631),
        (35.866, 7.88, 1.60311),
        (428.036, d8, None),
        (181.702, 1.8, 1.6228),
        (28.238, 4.41, 1.80384),  # 10
        (55.878, 3.33, None),
        (-94.5, 3.6, 1.80518),
        (-52.47, 1.8, 1.62041),
        (44.521, d14, None),
        (-302.461, 1.8, 1.6727),  # 15
        (55.8, 4.95, 1.6172),
        (-48.263, 8.8, None),
        (110.7, 3.15, 1.6175),
        (170.614, 22.35, None),
        (-63.0, 2.25, 1.80454),  # 20
        (468.471, 1.08, None),
        (109.205, 4.05, 1.54814),
        (-91.261, d23, None),  # 23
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
