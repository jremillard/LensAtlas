"""Telephoto lens, 13 elements, 199.997 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d5, d8, d14
    1: (1e10, 6.6433, 5.14048, 45.12495),
    2: (480.36, 14.2099, 17.75138, 32.51405),
    3: (272.36, 6.6433, 37.14078, 13.12465),
}


def rows(d5, d8, d14):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (197.7383, 2.5, 1.80384),  # 1
        (85.6098, 7.0, 1.49782),
        (-206.2828, 0.3, None),
        (71.6067, 6.0, 1.49782),
        (431.0537, d5, None),  # 5
        (79.0168, 2.5, 1.79631),
        (39.9554, 8.8, 1.60311),
        (478.742, d8, None),
        (196.4322, 2.0, 1.6228),
        (31.4573, 5.0, 1.80384),  # 10
        (62.3232, 3.7, None),
        (-105.6139, 4.0, 1.80518),
        (-58.945, 2.0, 1.62041),
        (49.1628, d14, None),
        (1206.1834, 2.0, 1.68893),  # 15
        (69.6055, 6.0, 1.62041),
        (-59.1728, 46.5, None),
        (-72.7684, 2.5, 1.77279),
        (-436.1421, 0.4, None),
        (86.7935, 6.0, 1.54814),  # 20
        (799.3808, 58.80843, None),  # 21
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
