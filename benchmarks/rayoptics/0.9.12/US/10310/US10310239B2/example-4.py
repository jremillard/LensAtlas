"""Projection lens, 7 elements, 1 mm, f/2.34. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (2.6018, 0.2062, 1.7725),  # 1
    (-13.174, 0.0077, None),
    (1.454, 0.1766, 1.92287),
    (3.0253, 0.0691, None),
    (0.0, 0.0768, 1.755),  # 5
    (0.4997, 0.5739, None),
    (0.0, 0.422, None),
    (-2.2416, 0.1152, 1.92287),
    (5.1883, 0.0461, None),
    (-5.7942, 0.2757, 1.51633),  # 10
    (-0.9959, 0.027, None),
    (6.3667, 0.3609, 1.51633),
    (-1.2076, 0.0077, None),
    (2.3721, 0.2459, 1.58913),
    (-4.9746, 0.2687, None),  # 15
    (0.0, 1.4972, 1.63854),
    (0.0, 0.4182, None),
    (0.0, 0.0845, 1.51633),
    (0.0, 0.055, None),  # 19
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
