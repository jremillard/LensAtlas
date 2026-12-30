"""Camera lens, 9 elements, 28.5 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (155.101, 4.16, 1.562),  # 1
    (-541.744, 0.3, None),
    (29.242, 3.0, 1.487),
    (13.031, 12.759, None),
    (22.898, 2.0, 1.8),  # 5
    (15.52, 8.692, None),
    (48.249, 3.2, 1.785),
    (-70.561, 1.967, None),
    (-24.204, 2.164, 1.805),
    (-1430.264, 0.844, None),  # 10
    (-94.529, 5.504, 1.8),
    (-19.767, 3.55, None),
    (45.215, 2.58, 1.847),
    (29.179, 1.7, None),
    (70.687, 8.0, 1.743),  # 15
    (-19.969, 2.7, 1.847),
    (-44.577, 40.27768, None),  # 17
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
