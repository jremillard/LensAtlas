"""Telephoto lens, 10 elements, 300 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (104.362, 3.28, 1.72916),  # 1
    (237.219, 0.06, None),
    (81.13, 5.86, 1.65844),
    (-224.294, 0.17, None),
    (-226.267, 1.98, 1.72047),  # 5
    (104.506, 81.81, None),
    (118.608, 1.98, 1.755),
    (59.823, 1.34, None),
    (634.826, 2.99, 1.53256),
    (-78.033, 1.54, None),  # 10
    (-84.901, 2.0, 1.755),
    (396.208, 25.32, None),
    (72.492, 3.0, 1.757),
    (-500.0, 1.98, 1.755),
    (192.068, 20.09, None),  # 15
    (-48.235, 1.99, 1.58267),
    (-201.397, 0.09, None),
    (135.6, 2.99, 1.757),
    (-390.113, 101.440451, None),  # 19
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
