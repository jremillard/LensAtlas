"""Camera lens, 7 elements, 5.35 mm, f/1.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.27  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (11.502, 1.785, 1.883),  # 1
    (42.806, 0.1, None),
    (3.535, 0.861, 1.72916),
    (2.038, 1.336, None),
    (9.253, 2.169, 1.71736),  # 5
    (13.281, 0.1, None),
    (0.0, 0.385, None),
    (-6.754, 0.8, 1.92286),
    (17.217, 1.672, 1.788),
    (-3.833, 0.227, None),  # 10
    (-19.867, 1.25, 1.816),
    (-8.7, 0.1, None),
    (7.544, 1.321, 1.816),
    (17.279, 2.724, None),
    (0.0, 1.541, 1.51633),  # 15
    (0.0, 0.1, None),
    (0.0, 0.4, 1.51633),
    (0.0, 0.130617, None),  # 18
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
