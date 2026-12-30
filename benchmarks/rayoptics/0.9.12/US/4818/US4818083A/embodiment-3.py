"""Zoom lens, 12 elements, 12 to 72 mm, f/1.2 to 1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.62  # no value depends on it

POSITIONS = {  # d6, d11, d18, d24, d28
    1: (1.0, 31.38, 21.754, 3.0, 6.733341),
    2: (17.251, 15.129, 16.513, 8.241, 6.733062),
    3: (27.885, 4.495, 18.24, 6.513, 6.733507),
}


def rows(d6, d11, d18, d24, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (123.7332, 1.5, 1.80518),  # 1
        (52.2449, 0.3, None),
        (56.2238, 7.2, 1.60311),
        (-161.1663, 0.15, None),
        (34.5295, 5.7, 1.60311),  # 5
        (114.2507, d6, None),
        (50.8351, 1.0, 1.834),
        (13.7931, 6.8, None),
        (-16.1577, 1.0, 1.6779),
        (22.2461, 3.7, 1.84666),  # 10
        (-161.9847, d11, None),
        (-1356.9084, 3.7, 1.834),
        (-44.0824, 1.0, None),
        (0.0, 3.0, None),
        (41.3545, 4.5, 1.6968),  # 15
        (-136.6095, 1.3, None),
        (-51.0155, 1.1, 1.84666),
        (351.8015, d18, None),
        (71.3423, 1.2, 1.84666),
        (32.6618, 1.1, None),  # 20
        (51.4512, 5.9, 1.48749),
        (-33.916, 0.15, None),
        (25.4014, 5.1, 1.48749),
        (-375.764, d24, None),
        (0.0, 14.0, 1.51633),  # 25
        (0.0, 1.0, None),
        (0.0, 6.0, 1.51633),
        (0.0, d28, None),  # 28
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
