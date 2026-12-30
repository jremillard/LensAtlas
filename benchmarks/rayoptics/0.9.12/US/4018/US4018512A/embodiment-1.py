"""Camera lens, 8 elements, 1 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (1.19931, 0.05, 1.51633),  # 1
    (0.53902, 0.502, None),
    (0.94324, 0.193, 1.77252),
    (-1.80218, 0.18, None),
    (-0.62505, 0.1, 1.72),  # 5
    (-0.37736, 0.03, 1.62606),
    (1.10829, 0.06, None),
    (-2.42094, 0.03, 1.69895),
    (1.28205, 0.12, 1.6968),
    (-0.83459, 0.01, None),  # 10
    (-3.53215, 0.08, 1.6968),
    (-1.01977, 0.01, None),
    (-18.1301, 0.08, 1.6968),
    (-2.17492, 1.071853, None),  # 14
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
