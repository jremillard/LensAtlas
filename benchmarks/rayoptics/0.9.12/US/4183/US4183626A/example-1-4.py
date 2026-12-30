"""Telephoto lens, 9 elements, 1000 mm, f/8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (578.008, 15.874, 1.60311),  # 1
    (-7066.554, 0.937, None),
    (315.448, 23.201, 1.55232),
    (-546.623, 11.013, 1.52944),
    (396.609, 0.937, None),  # 5
    (234.813, 21.003, 1.55232),
    (-606.08, 10.31, 1.52944),
    (366.945, 56.213, None),
    (2232.155, 12.944, 1.6425),
    (-361.749, 8.904, 1.6134),  # 10
    (181.98, 239.022, None),
    (-1815.223, 10.257, 1.58267),
    (24920.426, 19.404, 1.69895),
    (-719.289, 480.735, None),
    (0.0, 6.106, 1.52249),  # 15
    (0.0, 0.1090346, None),  # 16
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
