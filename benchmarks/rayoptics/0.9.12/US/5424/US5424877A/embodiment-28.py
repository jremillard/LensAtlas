"""Endoscope objective, 7 elements, 1 mm, f/6.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.2218, 1.7682),  # 1
    (6.346, 0.213, None),
    (0.0, 0.1775, 1.8044),
    (0.596, 0.2662, None),
    (0.0, 1.6546, 1.788),  # 5
    (0.0, 2.6693, 1.788),
    (-2.2567, 0.0913, None),
    (5.0192, 1.2513, 1.6516),
    (-1.4776, 0.9169, 1.84666),
    (-3.6779, 1.5384, None),  # 10
    (-1.8376, 0.5202, 1.78472),
    (-2.9083, 0.9106, 1.7859),
    (-2.4023, 1.93498, None),  # 13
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
