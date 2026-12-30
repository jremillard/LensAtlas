"""Camera lens, 10 elements, 157 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (72.427, 7.5, 1.4931),  # 1
    (-1440.237, 0.3, None),
    (47.753, 8.0, 1.4931),
    (199.5, 0.3, None),
    (41.436, 6.2, 1.72),  # 5
    (85.513, 1.6, None),
    (147.036, 4.4, 1.721),
    (26.936, 20.0, None),
    (0.0, 1.4, None),
    (-1169.071, 3.237, 1.7552),  # 10
    (-32.754, 2.428, 1.7106),
    (45.98, 5.568, None),
    (-70.516, 2.428, 1.58144),
    (-169.359, 9.33, None),
    (0.0, 6.922, None),  # 15
    (64.851, 3.965, 1.48749),
    (-71.659, 22.296, None),
    (-34.293, 1.6, 1.72342),
    (-270.051, 2.872, None),
    (119.655, 4.09, 1.7106),  # 20
    (-60.701, 27.994271, None),  # 21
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
