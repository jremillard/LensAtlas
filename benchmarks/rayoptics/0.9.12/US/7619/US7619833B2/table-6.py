"""Projection lens, 14 elements, 15.96 mm, f/2.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14  # not given in the patent
EPD = 0.8  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (41.354, 3.61, 1.62041),  # 1
    (262.482, 0.2, None),
    (36.681, 1.23, 1.8042),
    (11.607, 4.41, None),
    (58.769, 1.24, 1.7725),  # 5
    (18.259, 3.87, None),
    (-29.318, 4.0, 1.8061),
    (14.644, 8.2, 1.744),
    (-28.264, 0.88, None),
    (-706.626, 3.87, 1.80518),  # 10
    (-50.764, 7.8, None),
    (-19.287, 3.25, 1.5168),
    (-16.804, 21.43, None),
    (107.312, 4.0, 1.5168),
    (-25.637, 1.87, None),  # 15
    (-19.207, 1.25, 1.7725),
    (20.914, 5.93, 1.5168),
    (-35.122, 1.05, None),
    (41.129, 6.56, 1.48749),
    (-23.412, 0.21, None),  # 20
    (49.549, 1.49, 1.8061),
    (15.895, 7.95, 1.5168),
    (-624.138, 34.62, None),
    (-100.0, 3.0, 1.7725),
    (-44.0, 0.63, None),  # 25
    (0.0, 3.0, 1.48745),
    (0.0, 0.6312538, None),  # 27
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
