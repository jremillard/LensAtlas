"""Endoscope objective, 5 elements, 1 mm, f/7.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.1149, 1.51633),  # 1
    (0.4898, 0.9699, None),
    (0.0, 0.1149, 1.54869),
    (0.0, 0.1126, 1.7859),
    (-1.5407, 0.0689, None),  # 5
    (0.0, 0.2297, 1.51633),
    (0.0, 0.1149, None),
    (1.6505, 0.2527, 1.56384),
    (-0.6492, 0.1122, None),
    (-0.5428, 0.1149, 1.72825),  # 10
    (9.0796, 0.1149, 1.72916),
    (-1.5806, 0.1654, None),
    (0.0, 0.6892, 1.54869),
    (0.0, 2.0216, 1.68893),
    (0.0, 0.1263, 1.51633),  # 15
    (0.0, -0.18139, None),  # 16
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
