"""Zoom lens, 8 elements, 17.8 to 9.2 mm, f/1.61 to 1.52. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d19
    1: (11.688, 2.6, 0.4446543),
    2: (6.162, 7.321, 0.4450002),
    3: (1.0, 9.599, 0.4453452),
}


def rows(d4, d8, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (25.886, 1.2, 1.80518),  # 1
        (16.437, 1.55, None),
        (19.397, 3.8, 1.6968),
        (-99.352, d4, None),
        (-43.601, 0.9, 1.6968),  # 5
        (7.705, 1.4, None),
        (8.55, 2.5, 1.80518),
        (11.69, d8, None),
        (0.0, 1.6, None),
        (-39.214, 2.1, 1.7725),  # 10
        (-13.591, 0.1, None),
        (8.543, 2.8, 1.7725),
        (-38.61, 0.7, None),
        (-17.753, 3.4, 1.80518),
        (7.121, 0.9, None),  # 15
        (17.264, 3.1, 1.78831),
        (-15.192, 1.5, None),
        (0.0, 8.5, 1.5168),
        (0.0, d19, None),  # 19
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
