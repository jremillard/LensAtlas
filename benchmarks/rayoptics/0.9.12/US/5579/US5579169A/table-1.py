"""Wide-angle lens for an underwater camera, 9 elements, 12.32 mm, f/2.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 0.62  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, 1.33306),  # 1
    (54.988, 8.0, 1.5168),
    (39.999, 20.0, None),
    (107.519, 3.0, 1.67025),
    (17.841, 12.0, None),  # 5
    (62.107, 2.3, 1.6968),
    (17.236, 2.4, None),
    (30.492, 10.9, 1.59507),
    (-16.104, 13.5, 1.79668),
    (-37.279, 10.3, None),  # 10
    (77.9174, 1.5, 1.79631),
    (20.537, 4.7, 1.5186),
    (-50.576, 1.0, None),
    (76.226, 5.2, 1.5186),
    (-16.237, 1.5, 1.80518),  # 15
    (-23.312, 1.5, None),
    (0.0, 1.2, 1.5168),
    (0.0, 39.11005, None),  # 18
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
