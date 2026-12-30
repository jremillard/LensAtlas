"""Zoom lens, 9 elements, 1 to 2.7 mm, f/3.5 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d18
    1: (1.7942, 1.524538),
    2: (0.6054, 2.181339),
    3: (0.1215, 2.903197),
}


def rows(d8, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (23.9262, 0.1021, 1.618),  # 1
        (-9.4751, 0.0035, None),
        (3.9261, 0.0417, 1.83481),
        (0.8307, 0.299, None),
        (-14.8346, 0.0486, 1.6968),  # 5
        (2.4413, 0.1038, None),
        (1.4396, 0.1483, 1.7618),
        (6.4718, d8, None),
        (2.8732, 0.0962, 1.72916),
        (-6.2235, 0.0035, None),  # 10
        (1.2366, 0.117, 1.51633),
        (8.4407, 0.0035, None),
        (0.6543, 0.117, 1.51118),
        (1.1566, 0.1014, None),
        (4.0161, 0.1816, 1.84666),  # 15
        (0.6109, 0.15, None),
        (5.9169, 0.0917, 1.60342),
        (-1.4876, d18, None),  # 18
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
