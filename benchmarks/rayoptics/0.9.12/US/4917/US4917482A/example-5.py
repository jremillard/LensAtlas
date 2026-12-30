"""Zoom lens, 16 elements, 36.11 to 102 mm, f/3.6 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d15, d26, d30
    1: (1.2, 20.349, 6.236, 40.50333),
    2: (6.737, 12.585, 11.367, 40.50275),
    3: (15.493, 4.53, 14.388, 44.53938),
    4: (19.016, 2.5, 9.0, 54.57452),
}


def rows(d6, d15, d26, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (45.368, 1.9, 1.80518),  # 1
        (29.67, 0.0, None),
        (29.67, 6.137, 1.60311),
        (69.013, 0.1, None),
        (39.609, 5.3, 1.60311),  # 5
        (262.071, d6, None),
        (133.017, 1.2, 1.83481),
        (17.481, 4.0, None),
        (-53.536, 1.5, 1.80518),
        (-41.879, 1.2, 1.6968),  # 10
        (24.141, 3.146, None),
        (34.754, 1.7, 1.80518),
        (71.983, 0.3, None),
        (41.717, 1.5, 1.80518),
        (115.126, d15, None),  # 15
        (32.925, 2.9, 1.83481),
        (-108.673, 0.1, None),
        (21.713, 2.5, 1.7725),
        (53.475, 0.722, None),
        (779.405, 1.1, 1.80518),  # 20
        (32.872, 4.732, None),
        (305.579, 1.0, 1.834),
        (13.71, 4.3, 1.48749),
        (-38.43, 0.1, None),
        (81.192, 2.0, 1.60342),  # 25
        (-97.926, d26, None),
        (-46.358, 1.35, 1.834),
        (40.0, 1.494, None),
        (44.344, 4.941, 1.56732),
        (-33.411, d30, None),  # 30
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
