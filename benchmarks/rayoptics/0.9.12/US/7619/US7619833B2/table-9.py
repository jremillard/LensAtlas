"""Projection lens, 13 elements, 15.94 mm, f/2.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14  # not given in the patent
EPD = 0.8  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (69.108, 2.99, 1.5168),  # 1
    (-2683.657, 0.2, None),
    (28.808, 1.2, 1.834),
    (11.155, 6.0, None),
    (-90.818, 2.5, 1.7725),  # 5
    (28.133, 2.2, None),
    (-587.226, 1.58, 1.834),
    (13.772, 6.99, 1.7725),
    (-190.45, 2.02, None),
    (5055.671, 3.99, 1.80518),  # 10
    (-29.843, 7.08, None),
    (-21.215, 3.55, 1.497),
    (-16.947, 22.67, None),
    (100.731, 3.13, 1.62299),
    (-34.137, 1.68, None),  # 15
    (-21.403, 1.0, 1.7725),
    (18.563, 5.66, 1.56883),
    (-43.519, 4.03, None),
    (44.305, 6.21, 1.497),
    (-24.901, 0.2, None),  # 20
    (45.87, 1.2, 1.834),
    (16.296, 7.64, 1.48749),
    (-207.603, 34.63, None),
    (0.0, 3.0, 1.48745),
    (0.0, 0.6460773, None),  # 25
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
