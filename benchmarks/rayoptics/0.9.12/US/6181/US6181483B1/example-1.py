"""Wide-angle lens, 10 elements, 2.85 mm, f/2.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.14  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (25.09, 1.2, 1.72342),  # 1
    (9.143, 4.07, None),
    (79.407, 1.0, 1.66672),
    (10.81, 5.75, None),
    (28.34, 3.68, 1.80518),  # 5
    (-19.276, 0.1, None),
    (46.052, 1.0, 1.835),
    (7.711, 11.29, None),
    (49.022, 1.0, 1.84666),
    (-80.529, 3.65, None),  # 10
    (0.0, 1.5, None),
    (-43.25, 1.19, 1.835),
    (8.04, 0.95, None),
    (11.367, 3.32, 1.69895),
    (-12.899, 1.82, None),  # 15
    (66.169, 1.0, 1.84666),
    (7.424, 3.14, 1.48749),
    (-16.969, 0.1, None),
    (27.316, 4.73, 1.5168),
    (-10.076, 4.74, None),  # 20
    (0.0, 12.8, 1.70154),
    (0.0, 3.55, 1.5168),
    (0.0, 0.007864, None),  # 23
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
