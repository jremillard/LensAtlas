"""Zoom projection lens at its long end, 13 elements, 72 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (101.925, 5.8, 1.7552),  # 1
    (-287.915, 0.2, None),
    (146.852, 2.0, 1.48749),
    (31.448, 7.6, None),
    (-54.889, 2.0, 1.65844),  # 5
    (242.854, 4.618, None),
    (110.203, 7.1, 1.717),
    (-28.737, 2.0, 1.84666),
    (-57.608, 1.3, None),
    (41.776, 6.0, 1.7859),  # 10
    (64.07, 3.7, None),
    (0.0, 24.156, None),
    (156.591, 4.5, 1.84666),
    (-62.138, 2.0, 1.60342),
    (53.076, 4.8, None),  # 15
    (-39.409, 2.0, 1.58144),
    (379.803, 2.554, None),
    (-118.046, 2.0, 1.84666),
    (53.22, 11.6, 1.48749),
    (-45.326, 0.2, None),  # 20
    (198.754, 7.6, 1.62041),
    (-105.994, 0.2, None),
    (95.7, 10.7, 1.72342),
    (-117.863, 49.06901, None),  # 24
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
