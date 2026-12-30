"""Zoom lens, 13 elements, 36 to 97 mm, f/3.6 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d19, d23
    1: (0.8, 20.876, 11.0, 35.98086),
    2: (7.086, 10.027, 9.3, 48.5294),
    3: (15.253, 2.0, 8.2, 57.65615),
}


def rows(d5, d14, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (111.111, 1.7, 1.80518),  # 1
        (43.478, 7.5, 1.6968),
        (295.194, 0.1, None),
        (43.521, 4.5, 1.6968),
        (182.083, d5, None),  # 5
        (92.924, 1.3, 1.744),
        (16.759, 6.0, None),
        (-192.374, 1.0, 1.6968),
        (37.024, 0.1, None),
        (24.946, 3.8, 1.80518),  # 10
        (-100.0, 1.0, 1.66755),
        (154.409, 2.0, None),
        (-34.832, 1.0, 1.6968),
        (-173.81, d14, None),
        (28818.416, 2.5, 1.62135),  # 15
        (-36.755, 0.1, None),
        (17.914, 6.5, 1.52133),
        (-23.483, 2.0, 1.80741),
        (57.02, d19, None),
        (906.535, 4.0, 1.6779),  # 20
        (-23.143, 5.8, None),
        (-14.444, 1.5, 1.8075),
        (-24.692, d23, None),  # 23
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
