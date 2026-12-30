"""Zoom lens, 10 elements, 100 to 153.76 mm, f/4.63 to 7.13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d13, d21
    1: (3.53, 18.04, 19.229113),
    2: (5.3, 1.79, 70.339023),
}


def rows(d10, d13, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (50.7484, 5.73, 1.71725),  # 1
        (173.96, 3.44, None),
        (-99.7978, 2.65, 1.80501),
        (104.696, 12.75, None),
        (-280.9465, 4.07, 1.485),  # 5
        (-143.2412, 0.55, None),
        (51.8286, 1.94, 1.61868),
        (31.2293, 0.36, None),
        (36.1151, 6.42, 1.58776),
        (-94.9104, d10, None),  # 10
        (0.0, 5.13, None),
        (946.9778, 9.69, 1.62208),
        (-188.4805, d13, None),
        (-97.5346, 8.47, 1.61775),
        (-34.2705, 4.29, None),  # 15
        (-33.998, 3.09, 1.80502),
        (-123.0461, 8.02, None),
        (-35.0322, 4.15, 1.805),
        (-105.804, 0.18, None),
        (-147.2813, 6.09, 1.805),  # 20
        (-91.7896, d21, None),  # 21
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
print(json.dumps(out))
