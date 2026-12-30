"""Camera lens, 11 elements, 100 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (379.592, 17.14, 1.65844),  # 1
    (2022.604, 0.82, None),
    (203.363, 17.96, 1.713),
    (60.163, 13.67, None),
    (123.061, 5.31, 1.6968),  # 5
    (62.286, 15.1, None),
    (247.755, 26.94, 1.65844),
    (-2564.49, 0.41, None),
    (157.673, 4.49, 1.6968),
    (93.878, 8.98, None),  # 10
    (125.616, 31.43, 1.7495),
    (-934.694, 10.82, None),
    (-1846.653, 16.33, 1.56384),
    (-92.653, 19.18, None),
    (-115.51, 9.8, 1.74443),  # 15
    (-102.041, 3.27, 1.80518),
    (225.576, 5.71, None),
    (-696.873, 13.88, 1.74443),
    (-92.347, 0.41, None),
    (612.245, 15.1, 1.6968),  # 20
    (-193.061, 156.464692, None),  # 21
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
