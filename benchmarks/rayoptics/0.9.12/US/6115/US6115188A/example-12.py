"""Telephoto lens, 15 elements, 490.5 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 22
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (238.679, 15.0, 1.496999),  # 1
    (-610.46, 44.75, None),
    (120.122, 14.0, 1.496999),
    (20634.63, 3.19, None),
    (-413.582, 5.0, 1.815543),  # 5
    (187.061, 18.3, None),
    (119.641, 15.0, 1.43387),
    (-340.174, 0.5, None),
    (60.219, 8.0, 1.51633),
    (50.784, 26.66, None),  # 10
    (553.174, 9.0, 1.846658),
    (-88.877, 3.0, 1.850259),
    (111.984, 61.69, None),
    (218.219, 7.0, 1.725999),
    (-77.067, 2.5, 1.739998),  # 15
    (-269.93, 12.84, None),
    (189.621, 2.0, 1.725999),
    (31.1, 3.5, 1.846659),
    (50.03, 4.02, None),
    (-167.997, 2.0, 1.525416),  # 20
    (87.547, 4.04, None),
    (0.0, 6.0, None),
    (91.757, 4.5, 1.548141),
    (-285.197, 5.0, None),
    (83.67, 5.5, 1.595509),  # 25
    (-92.756, 2.0, 1.846659),
    (631.03, 20.0, None),
    (0.0, 30.0, None),
    (0.0, 2.0, 1.51633),
    (0.0, 75.46239, None),  # 30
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
