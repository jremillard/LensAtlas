"""Camera lens, 9 elements, 85 mm, f/1.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d3, d7, d16
    1: (1e10, 0.7516, 16.998, 38.19859),
    2: (2515.9, 1.4575, 12.7627, 41.72799),
    3: (732.15, 3.0041, 3.4835, 49.46069),
}


def rows(d3, d7, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (57.4021, 12.4, 1.6935),  # 1
        (-900.4057, 3.0, 1.75692),
        (363.1686, d3, None),
        (42.5483, 5.2, 1.80411),
        (70.2957, 4.5, None),  # 5
        (106.0933, 2.4, 1.71736),
        (31.1235, d7, None),
        (41.8779, 4.0, 1.80454),
        (107.7349, 2.8, None),
        (-78.9278, 2.2, 1.64831),  # 10
        (40.555, 7.6, None),
        (-89.3558, 2.0, 1.6727),
        (46.452, 10.9, 1.86994),
        (-58.3778, 0.2, None),
        (73.6735, 4.7, 1.78797),  # 15
        (542.5546, d16, None),  # 16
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
out["image_2"] = focus(lens)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_3"] = focus(lens)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
