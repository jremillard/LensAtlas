"""Zoom lens, 12 elements, 36 to 97 mm, f/3.6 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d23
    1: (0.6, 19.5, 45.14538),
    2: (9.232, 9.841, 54.80423),
    3: (17.282, 1.627, 63.01735),
}


def rows(d5, d13, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (100.0, 1.7, 1.80518),  # 1
        (41.667, 6.0, 1.6968),
        (161.207, 0.1, None),
        (46.432, 5.0, 1.6968),
        (472.657, d5, None),  # 5
        (76.494, 1.3, 1.6779),
        (14.824, 5.0, None),
        (-288.559, 1.0, 1.67),
        (30.217, 0.1, None),
        (21.171, 3.3, 1.80518),  # 10
        (581.057, 1.85, None),
        (-27.987, 1.0, 1.6783),
        (-315.766, d13, None),
        (306.401, 3.0, 1.5168),
        (-31.017, 0.15, None),  # 15
        (31.608, 3.0, 1.51728),
        (155.965, 0.1, None),
        (16.937, 3.0, 1.51728),
        (41.363, 3.1, None),
        (-90.315, 3.0, 1.80518),  # 20
        (19.765, 4.0, None),
        (149.356, 4.0, 1.60565),
        (-25.469, d23, None),  # 23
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
