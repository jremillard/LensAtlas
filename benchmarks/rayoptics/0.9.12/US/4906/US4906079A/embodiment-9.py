"""Zoom lens, 10 elements, 9.344 to 25.941 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.47  # no value depends on it

POSITIONS = {  # d4, d8, d10, d25
    1: (0.6, 0.687, 16.606, 0.2491378),
    2: (9.256, 1.372, 7.266, 0.2489011),
    3: (16.561, 0.5, 0.832, 0.2493006),
}


def rows(d4, d8, d10, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (24.1655, 1.75, 1.84666),  # 1
        (19.4072, 0.7, None),
        (21.3479, 6.3, 1.6968),
        (197.0232, d4, None),
        (38.6579, 0.9, 1.6968),  # 5
        (8.8816, 4.2, None),
        (-24.499, 1.0, 1.6968),
        (35.9947, d8, None),
        (20.9191, 2.6, 1.84666),
        (928.2106, d10, None),  # 10
        (0.0, 2.5, None),
        (18.1436, 6.0, 1.7725),
        (-43.3346, 0.85, None),
        (-17.9866, 3.0, 1.84666),
        (25.0721, 2.5792, None),  # 15
        (-2771.2828, 2.7, 1.6968),
        (-24.7556, 0.15, None),
        (73.8479, 3.6, 1.6968),
        (-26.1689, 0.0, None),
        (18.5533, 2.8, 1.6968),  # 20
        (59.0346, 8.9704, None),
        (0.0, 5.1, 1.54771),
        (0.0, 1.5, None),
        (0.0, 1.3, 1.51633),
        (0.0, d25, None),  # 25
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
