"""Zoom lens, 12 elements, 72.094 to 203.999 mm, f/4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9, d12, d17, d20
    1: (4.7155, 36.9907, 7.1439, 33.6629, 39.717322),
    2: (29.402, 20.8495, 17.5882, 27.2187, 46.161022),
    3: (58.4414, 13.9653, 7.1439, 5.5349, 67.843692),
}


def rows(d5, d9, d12, d17, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (116.127, 2.5, 1.80458),  # 1
        (66.003, 5.5, 1.51823),
        (339.394, 0.3, None),
        (64.596, 5.5, 1.5168),
        (1140.121, d5, None),  # 5
        (-63.967, 1.8, 1.6968),
        (26.175, 1.5, None),
        (27.841, 2.6, 1.80458),
        (62.585, d9, None),
        (350.611, 1.8, 1.7552),  # 10
        (60.534, 4.5, 1.5168),
        (-37.733, d12, None),
        (-27.164, 2.0, 1.7495),
        (-41.483, 0.1, None),
        (63.343, 1.7, 1.80384),  # 15
        (26.291, 6.0, 1.67003),
        (-53.244, d17, None),
        (101.552, 3.0, 1.71736),
        (-74.693, 1.7, 1.79668),
        (39.204, d20, None),  # 20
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
