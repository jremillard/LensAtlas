"""Wide-angle lens, 13 elements, 100 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (235.42, 24.39, 1.58913),  # 1
    (528.43, 0.73, None),
    (157.25, 7.8, 1.713),
    (71.55, 30.6, None),
    (176.04, 5.85, 1.713),  # 5
    (73.06, 19.08, None),
    (291.49, 16.1, 1.8061),
    (-1122.11, 4.88, None),
    (263.22, 4.88, 1.70154),
    (82.23, 19.88, None),  # 10
    (162.32, 17.07, 1.71736),
    (-866.09, 42.61, 1.51118),
    (-92.68, 10.73, None),
    (1474.59, 48.78, 1.7),
    (-75.14, 4.88, 1.71736),  # 15
    (206.32, 9.61, None),
    (-192.25, 4.88, 1.834),
    (170.73, 31.71, 1.51633),
    (-122.6, 0.73, None),
    (950.78, 21.46, 1.713),  # 20
    (-210.78, 0.73, None),
    (-5543.96, 21.95, 1.713),
    (-228.12, 178.061087, None),  # 23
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
