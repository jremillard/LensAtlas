"""Objective for an argon laser that writes through a quartz window, 9 elements, 27 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (43.64, 17.55, 1.751023),  # 1
    (-186.85, 0.025, None),
    (-186.85, 3.51, 1.501225),
    (17.09, 10.0, None),
    (99.8, 3.56, 1.696803),  # 5
    (48.42, 57.95, None),
    (998.8, 5.9, 1.610735),
    (112.75, 0.84, None),
    (62.74, 6.3, 1.656713),
    (-35.14, 9.0, None),  # 10
    (-25.0, 2.16, 1.657149),
    (20.93, 0.025, None),
    (20.93, 6.5, 1.726562),
    (31.82, 2.5, None),
    (58.85, 6.5, 1.656713),  # 15
    (-54.94, 0.08, None),
    (31.61, 4.94, 1.656713),
    (-129.8, 10.0, None),
    (0.0, 16.0, 1.4615),
    (0.0, 15.96839, None),  # 20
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
