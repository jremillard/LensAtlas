"""Camera lens, 8 elements, 100 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (2424.571, 8.017, 1.51633),  # 1
    (-614.107, 0.354, None),
    (161.699, 4.424, 1.80518),
    (48.498, 19.715, None),
    (-281.755, 3.54, 1.63854),  # 5
    (66.685, 11.875, None),
    (91.711, 15.928, 1.72151),
    (-293.883, 8.849, None),
    (85.902, 16.37, 1.72151),
    (-443.562, 10.335, None),  # 10
    (44.764, 13.22, 1.51633),
    (-98.593, 5.38, 1.80518),
    (40.207, 8.513, None),
    (1946.735, 6.849, 1.62041),
    (-64.01, 130.668422, None),  # 15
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
