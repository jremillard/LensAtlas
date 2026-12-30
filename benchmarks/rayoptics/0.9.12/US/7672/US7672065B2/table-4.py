"""Projection lens, 14 elements, 15.95 mm, f/2.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14  # not given in the patent
EPD = 0.8  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (31.347, 1.2, 1.834),  # 1
    (15.21, 4.78, None),
    (191.532, 3.01, 1.80518),
    (-41.224, 0.2, None),
    (-95.223, 1.2, 1.7725),  # 5
    (14.94, 4.85, None),
    (-32.233, 1.4, 1.80518),
    (19.101, 7.67, 1.72342),
    (-33.224, 0.36, None),
    (599.879, 3.94, 1.80518),  # 10
    (-36.665, 4.33, None),
    (-20.869, 3.6, 1.5168),
    (-17.536, 29.28, None),
    (-211.059, 3.37, 1.5168),
    (-20.603, 2.28, None),  # 15
    (-16.124, 1.0, 1.8061),
    (21.068, 6.22, 1.59551),
    (-30.035, 0.2, None),
    (42.487, 6.64, 1.497),
    (-22.539, 0.2, None),  # 20
    (49.857, 1.2, 1.8061),
    (15.643, 7.32, 1.5168),
    (-223.858, 34.0, None),
    (-100.0, 3.0, 1.7725),
    (-44.0, 0.63, None),  # 25
    (0.0, 3.0, 1.48745),
    (0.0, 0.6185031, None),  # 27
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
