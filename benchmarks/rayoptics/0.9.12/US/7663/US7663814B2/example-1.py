"""Camera lens, 6 elements, 14.03 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.7  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (-14.46, 1.8, 1.92286),  # 1
    (-20.738, 0.2, None),
    (16.639, 3.5, 1.883),
    (-2236.506, 0.2, None),
    (7.246, 3.3, 1.883),  # 5
    (12.927, 0.44, None),
    (21.777, 1.45, 1.92286),
    (4.343, 1.53, None),
    (0.0, 0.2, None),
    (8.188, 1.73, 1.788),  # 10
    (22.129, 1.58, 1.80518),
    (283.412, 5.24, None),  # 12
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
