"""Camera lens, 7 elements, 6.13 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.31  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (19.508, 1.0, 1.713),  # 1
    (4.838, 2.0, None),
    (31.435, 2.0, 1.80518),
    (80.325, 5.0, None),
    (-12.134, 2.0, 1.713),  # 5
    (-7.279, 2.0, None),
    (0.0, 2.0, None),
    (-5.195, 2.5, 1.785),
    (-6.0, 0.2, None),
    (9.789, 2.3, 1.785),  # 10
    (-20.227, 0.7, None),
    (-9.415, 1.5, 1.84666),
    (13.991, 0.8, None),
    (42.13, 2.5, 1.7725),
    (-10.832, 1.0, None),  # 15
    (0.0, 4.2, 1.51633),
    (0.0, 6.977832, None),  # 17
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
