"""Telephoto lens, 9 elements, 105 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (88.8, 4.3, 1.6935),  # 1
    (-5058.143, 7.5, None),
    (33.123, 5.7, 1.6968),
    (85.727, 1.0, None),
    (197.669, 2.0, 1.64831),  # 5
    (28.432, 25.72, None),
    (-29.85, 2.0, 1.62588),
    (-420.0, 7.2, 1.6935),
    (-40.824, 0.1, None),
    (228.247, 4.3, 1.6935),  # 10
    (-73.958, 1.0, None),
    (-92.055, 3.5, 1.80458),
    (-54.068, 12.71, None),
    (-39.156, 2.0, 1.80454),
    (124.976, 1.0, None),  # 15
    (110.0, 5.0, 1.76684),
    (-117.281, 43.625908, None),  # 17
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
