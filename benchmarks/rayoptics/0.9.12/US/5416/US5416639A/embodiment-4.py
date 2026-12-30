"""Zoom lens, 16 elements, 24.3 to 77.7 mm, f/4.5 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d16, d22, d27, d29
    1: (30.533, 2.0, 10.768, 1.15, 39.282376),
    2: (12.899, 5.433, 7.588, 18.531, 39.720342),
    3: (2.0, 12.592, 1.344, 28.514, 40.413651),
}


def rows(d9, d16, d22, d27, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (107.2744, 1.0, 1.834),  # 1
        (33.0005, 6.0916, None),
        (391.8495, 4.068, 1.68893),
        (-78.8483, 0.12, None),
        (328.1877, 1.0, 1.83481),  # 5
        (39.0346, 2.4526, None),
        (88.139, 1.3195, 1.497),
        (21.924, 3.7217, 1.84666),
        (32.4661, d9, None),
        (40.1886, 2.3684, 1.497),  # 10
        (71.8883, 0.12, None),
        (42.8479, 3.1911, 1.84666),
        (18.8614, 4.5062, 1.6968),
        (-188.0267, 0.12, None),
        (24.9476, 3.2335, 1.6968),  # 15
        (2564.0158, d16, None),
        (0.0, 0.6147, None),
        (-147.5174, 1.8812, 1.84666),
        (-18.8152, 1.0, 1.83481),
        (77.2279, 0.5264, None),  # 20
        (-68.8248, 1.0, 1.6968),
        (27.0982, d22, None),
        (752.3348, 3.7442, 1.56907),
        (-21.9848, 0.12, None),
        (55.3467, 5.2307, 1.497),  # 25
        (-19.2854, 1.0, 1.834),
        (-378.8459, d27, None),
        (1657.0512, 2.7117, 1.83481),
        (-97.0075, d29, None),  # 29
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
