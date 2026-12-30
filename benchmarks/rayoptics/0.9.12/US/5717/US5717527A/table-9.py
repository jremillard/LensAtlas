"""Zoom lens, 18 elements, 82.4 to 194 mm, f/4.35 to 5.81. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 23
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d17, d22, d33
    1: (1.99577, 2.00099, 58.59474, 54.017051),
    2: (0.82666, 18.55398, 26.4058, 69.651934),
    3: (1.99584, 30.93451, 2.33063, 81.344876),
}


def rows(d10, d17, d22, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (95.6946, 2.5, 1.86074),  # 1
        (52.2106, 4.4, None),
        (123.9374, 7.4, 1.86074),
        (-123.9374, 2.5, None),
        (1338.4617, 1.8, 1.6172),  # 5
        (55.4141, 9.5, None),
        (-49.5438, 1.8, 1.80384),
        (-202.7933, 0.1, None),
        (111.6994, 4.0, 1.69895),
        (2627.6977, d10, None),  # 10
        (192.3418, 4.5, 1.7481),
        (-192.3418, 0.1, None),
        (146.354, 1.8, 1.78472),
        (50.833, 6.4, 1.64),
        (-20243.61, 0.1, None),  # 15
        (64.975, 4.1, 1.48749),
        (137.1326, d17, None),
        (63.6793, 1.6, 1.80411),
        (31.2961, 4.5, 1.80458),
        (64.8973, 2.9, None),  # 20
        (-151.6662, 1.6, 1.8041),
        (78.5544, d22, None),
        (0.0, 1.0, None),
        (80.4808, 4.5, 1.6968),
        (-80.4808, 0.1, None),  # 25
        (29.2569, 11.8, 1.48749),
        (-52.5326, 1.4, 1.80384),
        (23.381, 4.5, 1.48749),
        (50.6888, 15.4, None),
        (121.1895, 6.4, 1.74077),  # 30
        (-35.5712, 5.2, None),
        (-29.7009, 1.4, 1.80411),
        (231.2567, d33, None),  # 33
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
