"""Wide-angle zoom lens for projection television, wide-angle end, 11 elements, f/2.54. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (1.428, 0.056, 1.65844),  # 1
    (0.564, 0.19, None),
    (-5.176, 0.048, 1.48749),
    (1.031, 0.03, None),
    (0.808, 0.09, 1.80518),  # 5
    (1.432, 0.471, None),
    (1.282, 0.104, 1.6968),
    (-2.478, 0.412, None),
    (4.844, 0.137, 1.63854),
    (-0.5, 0.052, 1.76182),  # 10
    (-1.758, 0.148, None),
    (-1.02, 0.044, 1.51742),
    (0.724, 0.093, 1.71736),
    (1.233, 0.284, None),
    (0.0, 0.06, 1.80518),  # 15
    (2.094, 0.054, None),
    (14.234, 0.171, 1.62041),
    (-1.14, 0.004, None),
    (1.632, 0.229, 1.65844),
    (-2.729, 0.14, None),  # 20
    (0.0, 0.919, 1.51633),
    (0.0, 0.3748144, None),  # 22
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
