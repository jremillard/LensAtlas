"""Telephoto lens, 14 elements, 296.99 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (159.069, 7.25, 1.48749),  # 1
    (-1234.289, 21.66, None),
    (81.413, 12.5, 1.43875),
    (-204.639, 0.5, None),
    (-235.149, 2.0, 1.7859),  # 5
    (833.104, 27.88, None),
    (61.034, 2.0, 1.71999),
    (35.478, 8.53, 1.43875),
    (205.759, 10.0, None),
    (0.0, 6.0, None),  # 10
    (343.549, 3.0, 1.92286),
    (-135.982, 0.5, None),
    (-106.323, 1.1, 1.69895),
    (56.725, 29.21, None),
    (0.0, 1.0, None),  # 15
    (81.892, 1.0, 1.85026),
    (33.821, 4.29, 1.48749),
    (-74.649, 2.25, None),
    (-88.206, 1.0, 1.497),
    (110.546, 2.3, None),  # 20
    (-107.075, 2.6, 1.84666),
    (-38.63, 3.0, None),
    (-43.284, 1.5, 1.7725),
    (48.41, 5.0, None),
    (53.727, 1.0, 1.84666),  # 25
    (33.3, 7.0, 1.72047),
    (-105.115, 65.311238, None),  # 27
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
