"""Objective for an image intensifier tube, with barrel distortion, 7 elements, 100 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (70.271, 14.684, 1.7484),  # 1
    (116.87, 37.968, None),
    (-133.776, 5.13, 1.7484),
    (106.926, 5.99, None),
    (1566.026, 9.584, 1.517421),  # 5
    (-108.898, 75.26, None),
    (158.527, 12.472, 1.788309),
    (-1431.138, 5.775, None),
    (76.027, 32.777, 1.788309),
    (-102.083, 4.208, 1.805182),  # 10
    (231.409, 5.99, None),
    (0.0, 56.891, 1.805182),
    (0.0, 0.737, None),
    (79.992, 5.775, 1.62049),
    (53.64, 8.885, None),  # 15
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
