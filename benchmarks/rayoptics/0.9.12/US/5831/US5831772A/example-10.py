"""Zoom lens, 10 elements, 39 to 104.46 mm, f/3.7 to 8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d19
    1: (3.0, 11.28, 7.155609),
    2: (6.75, 5.13, 26.509991),
    3: (14.3, 1.16, 50.338593),
}


def rows(d4, d13, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (66.15, 1.5, 1.84666),  # 1
        (38.83, 0.5, None),
        (25.03, 2.5, 1.48749),
        (-284.26, d4, None),
        (0.0, 2.0, None),  # 5
        (-13.76, 1.0, 1.48749),
        (15.81, 8.23, 1.56138),
        (-20.42, 2.18, None),
        (-121.57, 1.8, 1.48749),
        (-29.42, 0.12, None),  # 10
        (52.63, 4.0, 1.48749),
        (-14.07, 1.1, 1.84666),
        (-28.0, d13, None),
        (-41.63, 2.6, 1.84666),
        (-20.73, 0.12, None),  # 15
        (-30.78, 1.3, 1.6968),
        (104.08, 5.5, None),
        (-15.07, 1.5, 1.713),
        (-58.23, d19, None),  # 19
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
