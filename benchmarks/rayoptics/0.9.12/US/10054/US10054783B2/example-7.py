"""Endoscope objective with a variable direction of view, 5 elements, 1.584 mm, f/4.479. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.079  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (2.932838, 0.2000473, 1.806098),  # 1
    (0.9752386, 0.2364146, None),
    (0.0, 0.5, 2.0033),
    (0.0, 0.5, 2.0033),
    (0.0, 0.1, None),  # 5
    (0.0, 0.65, 2.0033),
    (0.0, 0.5, 2.0033),
    (0.0, 0.12, None),
    (0.0, 0.03, None),
    (0.0, 0.600142, 2.0033),  # 10
    (0.0, 0.600142, 2.0033),
    (0.0, 0.13, None),
    (-4.357899, 0.4000947, 1.806098),
    (-2.450486, 0.03, None),
    (3.676665, 0.5, 1.882997),  # 15
    (-9.095195, 0.3749307, None),
    (3.451026, 0.25, 1.84666),
    (1.273489, 0.7, 1.496999),
    (0.0, 0.03, None),
    (0.0, 0.3, 1.51633),  # 20
    (0.0, 1.840969, None),
    (0.0, 0.4000947, 1.51633),
    (0.0, 0.35, 1.6135),  # 23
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
