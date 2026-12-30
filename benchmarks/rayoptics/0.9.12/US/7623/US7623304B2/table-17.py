"""Projection lens, 12 elements, 15.93 mm, f/2.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12  # not given in the patent
EPD = 0.8  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (40.942, 1.2, 1.8042),  # 1
    (15.297, 5.22, None),
    (-380.238, 3.18, 1.8061),
    (-39.46, 0.2, None),
    (119.368, 1.2, 1.8042),  # 5
    (15.948, 12.15, None),
    (-370.445, 2.72, 1.68893),
    (-49.85, 2.21, None),
    (-20.331, 3.65, 1.48749),
    (-15.732, 15.6, None),  # 10
    (41.323, 2.38, 1.84666),
    (130.811, 6.82, None),
    (-23.565, 1.2, 1.7433),
    (20.969, 7.34, 1.5168),
    (-29.229, 0.2, None),  # 15
    (36.976, 6.34, 1.497),
    (-27.352, 0.2, None),
    (39.53, 1.28, 1.84666),
    (20.523, 1.53, None),
    (34.524, 3.56, 1.5168),  # 20
    (-31362.788, 34.0, None),
    (35.0, 20.0, 1.5168),
    (0.0, 0.63, None),
    (0.0, 3.0, 1.48745),
    (0.0, 0.6308059, None),  # 25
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
