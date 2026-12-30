"""Projection lens, 13 elements, 15.93 mm, f/2.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15  # not given in the patent
EPD = 0.8  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (24.637, 1.2, 1.80518),  # 1
    (13.817, 5.58, None),
    (227.218, 3.47, 1.69895),
    (-48.099, 0.2, None),
    (794.448, 1.2, 1.8042),  # 5
    (17.529, 2.48, None),
    (177.769, 1.2, 1.8042),
    (29.046, 7.3, None),
    (386.847, 3.98, 1.56883),
    (-30.317, 2.47, None),  # 10
    (-17.338, 3.49, 1.48749),
    (-15.381, 9.11, None),
    (52.31, 3.15, 1.80518),
    (-6028.067, 18.21, None),
    (-59.436, 6.68, 1.8061),  # 15
    (23.333, 5.17, 1.48749),
    (-37.431, 5.71, None),
    (33.512, 5.55, 1.48749),
    (-40.338, 1.2, None),
    (39.729, 1.2, 1.80518),  # 20
    (20.288, 1.01, None),
    (27.6, 4.73, 1.48749),
    (-151.166, 34.0, None),
    (-100.0, 3.0, 1.7725),
    (-44.0, 0.63, None),  # 25
    (0.0, 3.0, 1.48745),
    (0.0, 0.6328308, None),  # 27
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
