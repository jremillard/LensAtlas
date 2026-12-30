"""Zoom lens, 13 elements, 82.2 to 233.6 mm, f/4.6 to 6.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d20, d25
    1: (3.3, 22.913, 18.566, 29.195237),
    2: (25.679, 7.665, 7.464, 51.215762),
    3: (34.769, 1.036, 0.874, 75.751498),
}


def rows(d5, d13, d20, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (103.105, 1.7, 1.61293),  # 1
        (47.562, 6.46, 1.4931),
        (-214.862, 0.1, None),
        (50.735, 3.82, 1.4931),
        (247.066, d5, None),  # 5
        (-70.232, 1.83, 1.713),
        (33.675, 1.0, None),
        (20.095, 2.0, 1.51728),
        (24.008, 2.0, None),
        (30.117, 1.215, 1.51728),  # 10
        (19.468, 1.0, None),
        (27.326, 2.75, 1.67339),
        (157.462, d13, None),
        (0.0, 1.38, None),
        (86.768, 1.3, 1.84666),  # 15
        (28.577, 2.46, None),
        (46.617, 2.84, 1.5168),
        (-58.745, 0.4, None),
        (34.744, 4.55, 1.5168),
        (-42.47, d20, None),  # 20
        (488.716, 1.08, 1.713),
        (24.791, 1.54, None),
        (-153.247, 3.48, 1.67339),
        (-17.314, 1.13, 1.7545),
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
