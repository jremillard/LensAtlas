"""Zoom lens, 12 elements, 70.604 to 202.428 mm, f/4 to 5.68. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d22
    1: (3.2658, 16.1032, 40.261476),
    2: (29.7002, 7.4697, 49.84898),
    3: (36.9403, 1.1666, 66.687821),
}


def rows(d5, d10, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (88.1409, 1.875, 1.86074),  # 1
        (57.3386, 6.5, 1.5168),
        (-240.0927, 0.125, None),
        (133.2533, 3.125, 1.51454),
        (762.7255, d5, None),  # 5
        (-129.5266, 1.375, 1.6516),
        (20.7128, 3.5, 1.86074),
        (41.5763, 3.875, None),
        (-44.7701, 1.375, 1.80411),
        (247.9675, d10, None),  # 10
        (109.4866, 5.0, 1.53172),
        (-36.4263, 0.125, None),
        (49.5668, 6.375, 1.5168),
        (-28.3293, 1.375, 1.7552),
        (1240.2446, 0.375, None),  # 15
        (20.5191, 3.5, 1.5168),
        (35.9424, 2.75, None),
        (0.0, 29.0, None),
        (-14.3107, 1.5, 1.76684),
        (-26.2535, 0.125, None),  # 20
        (1451.1245, 3.375, 1.80458),
        (-61.7409, d22, None),  # 22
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
