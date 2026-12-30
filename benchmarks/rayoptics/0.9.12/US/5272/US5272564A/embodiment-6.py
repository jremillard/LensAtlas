"""Zoom lens, 13 elements, 100 to 299.699 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d12, d15, d23
    1: (2.582, 38.097, 19.984, 59.832765),
    2: (40.076, 19.307, 1.28, 59.833246),
    3: (52.574, 0.516, 7.573, 59.831289),
}


def rows(d7, d12, d15, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (99.5, 8.5, 1.48749),  # 1
        (-7719.42, 14.321, None),
        (78.0, 3.0, 1.80384),
        (52.3, 12.3, 1.48749),
        (731.524, 2.003, None),  # 5
        (6200.0, 3.0, 1.7495),
        (279.087, d7, None),
        (-740.0, 2.4, 1.65844),
        (43.7, 11.6, None),
        (-53.0, 2.4, 1.6968),  # 10
        (51.5, 3.4, 1.80518),
        (-441.353, d12, None),
        (134.0, 5.8, 1.5186),
        (-34.222, 2.5, 1.80384),
        (-58.775, d15, None),  # 15
        (47.4, 4.8, 1.48749),
        (-147.0, 5.8, None),
        (-144.987, 3.0, 1.7552),
        (1615.775, 42.5, None),
        (119.438, 4.0, 1.62004),  # 20
        (-432.036, 4.2, None),
        (-34.75, 3.0, 1.6968),
        (-75.912, d23, None),  # 23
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
