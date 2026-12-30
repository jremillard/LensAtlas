"""Reproduction lens, 8 elements, 100 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (128.258, 6.48, 1.6385),  # 1
    (377.42, 0.648, None),
    (38.492, 7.776, 1.6385),
    (100.624, 0.648, None),
    (37.705, 5.832, 1.6385),  # 5
    (53.286, 0.194, None),
    (35.748, 4.536, 1.5688),
    (77.632, 2.592, 1.783),
    (19.134, 23.328, None),
    (-17.102, 2.592, 1.74),  # 10
    (-31.184, 0.324, None),
    (-43.917, 6.48, 1.651),
    (-24.847, 0.194, None),
    (-78.162, 7.77, 1.651),
    (-37.016, 48.438836, None),  # 15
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
