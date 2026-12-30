"""Endoscope objective, 6 elements, 1 mm, f/3.045. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (3.3197, 0.2583, 1.883),  # 1
    (0.6814, 0.8784, None),
    (1.8634, 0.4254, 1.741),
    (129.9784, 0.2067, None),
    (-61.4126, 0.4274, 1.741),  # 5
    (-1.6314, 0.0572, None),
    (0.0, 0.0572, None),
    (3.9424, 0.6651, 1.51633),
    (-0.5959, 0.2287, 1.80518),
    (-1.1681, 0.0517, None),  # 10
    (0.0, 0.2859, 1.53172),
    (0.0, 0.4031, None),
    (-3.1629, 0.2287, 1.72825),
    (62.5974, 0.5718, None),
    (0.0, 0.2859, 1.51633),  # 15
    (0.0, -0.1132475, None),  # 16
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
