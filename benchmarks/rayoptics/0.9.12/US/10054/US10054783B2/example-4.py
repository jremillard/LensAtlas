"""Endoscope objective with a variable direction of view, 5 elements, 1 mm, f/3.73. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (5.617835, 0.1791428, 1.806098),  # 1
    (0.819238, 0.2025591, None),
    (0.0, 0.4477511, 2.0033),
    (0.0, 0.4477511, 2.0033),
    (0.0, 0.08955022, None),  # 5
    (0.0, 0.5820765, 2.0033),
    (0.0, 0.4477511, 2.0033),
    (0.0, 0.1074603, None),
    (0.0, 0.02686507, None),
    (0.0, 0.5373013, 2.0033),  # 10
    (0.0, 0.5373013, 2.0033),
    (0.0, 0.1164153, None),
    (-13.4875, 0.3582857, 1.806098),
    (-2.391508, 0.02686507, None),
    (2.447604, 0.4477511, 1.882997),  # 15
    (18.23645, 0.2325315, None),
    (2.986169, 0.2238756, 1.84666),
    (1.052876, 0.6268516, 1.496999),
    (-5.667179, 1.478543, None),
    (0.0, 0.3582857, 1.51633),  # 20
    (0.0, 0.3134258, 1.6135),  # 21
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
