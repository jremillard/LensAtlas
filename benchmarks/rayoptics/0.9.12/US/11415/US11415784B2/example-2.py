"""Lens, 10 elements, 33 mm, f/4.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (56.1478, 2.0145, 1.7847),  # 1
    (-34.5217, 0.2319, None),
    (-20.4667, 0.571, 1.673),
    (11.1699, 2.1594, None),
    (11.6243, 2.3304, 1.618),  # 5
    (-22.1368, 5.3942, None),
    (0.0, 1.7826, None),
    (-7.2139, 1.0087, 1.65412),
    (34.7652, 0.6, None),
    (-23.9472, 1.3188, 1.497),  # 10
    (-9.2081, 0.0435, None),
    (40.287, 2.942, 1.618),
    (-11.8852, 3.1821, None),
    (51.8174, 1.4493, 1.80518),
    (-51.8174, 1.2319, None),  # 15
    (-46.8435, 0.15, 1.8044),
    (8.0, 0.7225, 1.8044),
    (14.2038, 2.087, None),
    (15.7562, 2.087, 1.48749),
    (55.9333, 24.5278, None),  # 20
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
