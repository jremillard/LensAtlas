"""Converter lens, 9 elements, -102.03 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (174.802, 2.35, 1.80809),  # 1
    (-85.576, 4.35, None),
    (-71.639, 1.2, 1.90043),
    (15.694, 10.0, 1.673),
    (-29.375, 1.2, 1.8515),  # 5
    (36.929, 0.2, None),
    (31.316, 5.07, 1.738),
    (-149.258, 4.46, None),
    (-65.254, 1.5, 1.90043),
    (32.26, 11.79, 1.673),  # 10
    (-29.549, 1.6, 2.001),
    (-367.485, 1.95, None),
    (-317.571, 11.11, 1.54814),
    (-26.17, -190.14372, None),  # 14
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
