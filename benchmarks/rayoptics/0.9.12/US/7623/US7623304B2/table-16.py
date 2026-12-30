"""Projection lens, 11 elements, 15.93 mm, f/2.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13  # not given in the patent
EPD = 0.8  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (31.413, 1.2, 1.8061),  # 1
    (14.337, 5.55, None),
    (-784.53, 3.44, 1.6398),
    (-34.88, 0.2, None),
    (-166.996, 1.2, 1.8042),  # 5
    (18.218, 9.34, None),
    (1079.637, 4.77, 1.702),
    (-37.625, 2.22, None),
    (-18.666, 3.24, 1.48749),
    (-15.957, 14.33, None),  # 10
    (56.029, 2.37, 1.80518),
    (1428.885, 8.53, None),
    (-44.745, 6.93, 1.7859),
    (20.221, 6.17, 1.5168),
    (-40.74, 5.77, None),  # 15
    (35.589, 5.88, 1.48749),
    (-33.616, 0.2, None),
    (35.624, 1.2, 1.84666),
    (19.755, 1.05, None),
    (26.066, 4.6, 1.48749),  # 20
    (-186.323, 34.63, None),
    (0.0, 3.0, 1.48745),
    (0.0, 0.635233, None),  # 23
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
