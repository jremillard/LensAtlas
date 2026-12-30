"""Projection lens, 14 elements, 15.97 mm, f/2.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14  # not given in the patent
EPD = 0.8  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (32.106, 1.5, 1.834),  # 1
    (14.894, 4.44, None),
    (95.965, 3.05, 1.80518),
    (-48.411, 0.2, None),
    (-1996.799, 2.01, 1.7725),  # 5
    (13.641, 5.39, None),
    (-21.536, 1.4, 1.80518),
    (18.684, 8.09, 1.72342),
    (-26.697, 0.2, None),
    (251.873, 4.06, 1.80518),  # 10
    (-37.708, 2.92, None),
    (-20.561, 3.5, 1.48749),
    (-17.522, 27.15, None),
    (-172.734, 7.81, 1.48749),
    (-19.778, 1.09, None),  # 15
    (-17.414, 1.0, 1.8061),
    (23.08, 6.02, 1.60342),
    (-32.704, 0.2, None),
    (39.122, 6.31, 1.48749),
    (-25.803, 0.2, None),  # 20
    (43.911, 1.2, 1.834),
    (16.217, 7.23, 1.48749),
    (-169.264, 34.0, None),
    (-100.0, 3.0, 1.7725),
    (-44.0, 0.63, None),  # 25
    (0.0, 3.0, 1.48745),
    (0.0, 0.6309369, None),  # 27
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
