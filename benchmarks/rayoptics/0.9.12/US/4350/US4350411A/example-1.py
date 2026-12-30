"""Transfer lens of a cockpit display, 8 elements, f/1.02. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (707.31, 5.319, 1.80518),  # 1
    (124.264, 24.095, None),
    (630.258, 32.653, 1.691),
    (-163.861, 155.839, None),
    (451.613, 6.636, 1.80518),  # 5
    (158.646, 51.876, 1.5168),
    (-167.162, 2.37, None),
    (167.162, 52.245, 1.62041),
    (-517.39, 7.953, 1.62004),
    (1129.909, 189.598, None),  # 10
    (-103.884, 7.637, 1.5168),
    (-158.646, 38.13, None),
    (-103.884, 8.874, 1.5168),
    (-158.646, 149.982, None),  # 14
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
