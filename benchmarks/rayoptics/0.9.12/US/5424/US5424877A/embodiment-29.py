"""Endoscope objective, 7 elements, 1 mm, f/6.39. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.2128, 1.7682),  # 1
    (7.7761, 0.2043, None),
    (0.0, 0.1702, 1.8044),
    (0.5628, 0.2553, None),
    (0.0, 0.4043, 1.788),  # 5
    (0.0, 0.0477, None),
    (0.0, 1.1018, 1.788),
    (0.0, 2.5561, 1.788),
    (-1.9303, 0.128, None),
    (3.4711, 1.1916, 1.60311),  # 10
    (-1.7822, 0.4257, 1.84666),
    (-3.2985, 0.9362, None),
    (-1.2017, 1.2461, 1.78472),
    (0.0, 0.78, 1.713),
    (-2.0041, 1.68415, None),  # 15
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
