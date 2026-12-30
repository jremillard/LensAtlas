"""Telephoto lens, 14 elements, 294.6 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (155.346, 17.0, 1.496999),  # 1
    (-255.011, 0.15, None),
    (105.911, 12.0, 1.43875),
    (1180.529, 4.36, None),
    (-309.541, 4.5, 1.772499),  # 5
    (140.895, 14.92, None),
    (80.148, 15.0, 1.496999),
    (13727.84, 0.15, None),
    (53.615, 5.0, 1.581439),
    (43.375, 34.0, None),  # 10
    (167.036, 3.99, 1.846659),
    (-683.959, 0.58, None),
    (-425.247, 2.2, 1.882997),
    (80.847, 22.54, None),
    (0.0, 7.64, None),  # 15
    (151.995, 1.8, 1.846658),
    (39.448, 8.7, 1.816),
    (-229.473, 1.0, None),
    (69.553, 5.0, 1.846658),
    (-140.993, 1.7, 1.754998),  # 20
    (34.675, 5.52, None),
    (-109.578, 1.65, 1.834807),
    (80.898, 2.5, None),
    (118.731, 4.7, 1.725999),
    (-241.783, 2.64, None),  # 25
    (52.272, 6.0, 1.48749),
    (323.032, 10.0, None),
    (0.0, 2.0, 1.51633),
    (0.0, 65.59839, None),  # 29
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
