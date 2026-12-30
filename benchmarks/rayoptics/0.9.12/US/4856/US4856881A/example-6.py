"""Camera lens, 8 elements, 13.5 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.67  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (55.86, 3.5, 1.80518),  # 1
    (9208.8, 0.15, None),
    (29.57, 1.9, 1.6968),
    (11.11, 25.15, None),
    (-22.45, 1.9, 1.53113),  # 5
    (15.97, 3.5, 1.804),
    (42.79, 4.5, None),
    (0.0, 1.2, None),
    (-193.19, 3.8, 1.6968),
    (-23.68, 0.15, None),  # 10
    (47.69, 6.0, 1.60311),
    (-15.6, 2.5, 1.84666),
    (-48.83, 4.76, None),
    (34.73, 3.6, 1.713),
    (-116.78, 14.0, None),  # 15
    (0.0, 5.4, 1.51633),
    (0.0, 6.124648, None),  # 17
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
