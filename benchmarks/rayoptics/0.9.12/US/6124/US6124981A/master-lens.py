"""Telephoto lens, 8 elements, 293.27 mm, f/2.93. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 6.0, 1.51633),  # 1
    (0.0, 1.0, None),
    (131.303, 15.5, 1.43387),
    (-472.659, 0.69, None),
    (109.103, 18.23, 1.497),  # 5
    (-450.65, 3.45, None),
    (-345.086, 5.55, 1.72047),
    (274.876, 31.3, None),
    (47.161, 6.1, 1.58913),
    (41.324, 17.08, None),  # 10
    (-214.529, 6.0, 1.80518),
    (-72.608, 2.5, 1.6134),
    (84.898, 33.2, None),
    (172.436, 2.5, 1.6968),
    (55.38, 8.0, 1.618),  # 15
    (-280.316, 3.0, None),
    (0.0, 33.5, None),
    (0.0, 2.0, 1.51633),
    (0.0, 77.409293, None),  # 19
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
