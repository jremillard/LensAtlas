"""Zoom lens, 28 elements, 12.28 to 212.38 mm, f/2.25 to 2.54. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 35
EPD = 0.61  # no value depends on it

POSITIONS = {  # d16, d23, d30, d34, d55
    1: (5.19, 160.25, 4.5, 4.34, 18.04147),
    2: (110.48, 27.47, 3.94, 32.39, 18.03794),
    3: (120.68, 4.16, 4.5, 44.93, 18.04655),
}


def rows(d16, d23, d30, d34, d55):
    """Surfaces 1 to 55: radius (0 is flat), thickness, index."""
    return [
        (350.81, 4.3, 1.7725),  # 1
        (110.28, 43.0, None),
        (-371.42, 3.8, 1.7725),
        (1520.4, 1.0, None),
        (203.02, 12.8, 1.84665),  # 5
        (547.51, 3.5, None),
        (131.92, 23.0, 1.43875),
        (-2447.0, 0.2, None),
        (242.88, 3.7, 1.80517),
        (115.64, 10.0, None),  # 10
        (204.65, 16.0, 1.497),
        (-450.67, 0.2, None),
        (207.68, 11.8, 1.497),
        (-5428.9, 0.2, None),
        (180.0, 10.0, 1.618),  # 15
        (662.36, d16, None),
        (64.401, 3.0, 1.741),
        (48.56, 11.0, None),
        (-148.2, 2.0, 1.80609),
        (54.067, 8.7, None),  # 20
        (-66.091, 2.0, 1.72916),
        (54.06, 8.3, 1.84665),
        (-287.63, d23, None),
        (-196.19, 5.0, 1.497),
        (-87.133, 0.2, None),  # 25
        (431.0, 2.4, 1.84665),
        (83.964, 11.5, 1.497),
        (-106.38, 0.2, None),
        (88.03, 8.0, 1.497),
        (-264.76, d30, None),  # 30
        (1540.1, 6.0, 1.497),
        (-152.19, 0.2, None),
        (116.55, 6.0, 1.497),
        (552.65, d34, None),
        (0.0, 6.5, None),  # 35
        (-42.14, 2.0, 1.7725),
        (27.387, 7.4, 1.84665),
        (-56.752, 2.3, None),
        (-33.688, 2.0, 1.804),
        (91.199, 3.7, None),  # 40
        (-32.938, 10.0, 1.73399),
        (-27.018, 10.0, None),
        (-208.566, 8.0, 1.5168),
        (-38.282, 0.2, None),
        (86.937, 5.0, 1.51741),  # 45
        (-50.342, 2.0, 1.8348),
        (37.449, 5.0, None),
        (157.415, 12.3, 1.5168),
        (-24.021, 2.0, 1.80517),
        (-49.704, 0.2, None),  # 50
        (109.695, 9.7, 1.5168),
        (-39.63, 0.0, None),
        (0.0, 50.0, 1.6968),
        (0.0, 19.0, 1.51633),
        (0.0, d55, None),  # 55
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
