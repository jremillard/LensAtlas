"""Copying lens, 8 elements, 100 mm, f/10. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (20.378, 4.928, 1.741),  # 1
    (26.359, 0.068, None),
    (17.241, 2.0, 1.69895),
    (13.834, 5.216, None),
    (96.444, 2.354, 1.4645),  # 5
    (-89.888, 2.705, 1.62374),
    (481.816, 2.899, None),
    (0.0, 2.899, None),
    (-481.816, 2.705, 1.62374),
    (89.888, 2.354, 1.4645),  # 10
    (-96.444, 5.216, None),
    (-13.834, 2.0, 1.69895),
    (-17.241, 0.068, None),
    (-26.359, 4.928, 1.741),
    (-20.378, 179.025907, None),  # 15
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
