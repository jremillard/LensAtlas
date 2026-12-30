"""Telephoto lens with rear converter, 7 elements, 87.5 mm, f/7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (12.751, 3.826, 1.7885),  # 1
    (34.311, 0.9, None),
    (-58.87, 2.247, 1.6727),
    (11.206, 1.078, None),
    (56.3, 1.061, 1.65446),  # 5
    (10.264, 4.162, 1.805),
    (-28.811, 1.2, None),
    (0.0, 1.2, None),
    (240.884, 0.773, 1.834),
    (13.598, 0.998, None),  # 10
    (11.711, 2.926, 1.62588),
    (-14.604, 1.525, None),
    (-11.375, 0.774, 1.85),
    (-754.775, 51.39025, None),  # 14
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
