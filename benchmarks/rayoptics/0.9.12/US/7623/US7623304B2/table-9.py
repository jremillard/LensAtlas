"""Projection lens, 13 elements, 15.93 mm, f/2.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15  # not given in the patent
EPD = 0.8  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (25.98, 1.2, 1.834),  # 1
    (13.482, 6.38, None),
    (-130.826, 3.18, 1.834),
    (-36.605, 0.2, None),
    (-196.491, 1.2, 1.8042),  # 5
    (21.131, 2.28, None),
    (236.371, 2.78, 1.84666),
    (31.509, 6.41, None),
    (1282.571, 3.97, 1.713),
    (-33.675, 2.91, None),  # 10
    (-18.143, 3.98, 1.48749),
    (-15.82, 0.2, None),
    (54.974, 4.0, 1.84666),
    (1357.46, 26.83, None),
    (-37.349, 1.2, 1.8042),  # 15
    (21.968, 5.12, 1.48749),
    (-29.35, 6.64, None),
    (41.567, 5.83, 1.48749),
    (-29.086, 0.2, None),
    (39.912, 1.2, 1.8061),  # 20
    (16.339, 6.93, 1.48749),
    (-157.065, 34.0, None),
    (-100.0, 3.0, 1.7725),
    (-44.0, 0.63, None),
    (0.0, 3.0, 1.48745),  # 25
    (0.0, 0.638727, None),  # 26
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
