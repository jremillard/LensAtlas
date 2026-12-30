"""Television zoom lens, 32 elements, 6.77373 to 175.5963 mm, f/1.57 to 2.309. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 42
EPD = 0.34  # no value depends on it

POSITIONS = {  # d24, d32, d41, d62
    1: (3.8904, 165.54272, 2.64069, 13.87407),
    2: (99.00879, 2.16585, 70.90681, 13.87228),
}


def rows(d24, d32, d41, d62):
    """Surfaces 1 to 62: radius (0 is flat), thickness, index."""
    return [
        (392.15, 4.302, 1.70768),  # 1
        (107.136, 32.892, None),
        (-948.88, 4.102, 1.74392),
        (1201.85, 11.161, None),
        (-302.265, 3.801, 1.74677),  # 5
        (315.573, 1.0, None),
        (238.234, 13.464, 1.80518),
        (4262.155, 2.242, None),
        (4518.562, 3.601, 1.80518),
        (448.463, 0.714, None),  # 10
        (489.201, 22.512, 1.43875),
        (-182.733, 0.12, None),
        (-501.94, 8.123, 1.43875),
        (-419.093, 34.541, None),
        (274.814, 18.75, 1.43387),  # 15
        (-333.425, 0.121, None),
        (199.992, 3.801, 1.7739),
        (128.805, 1.156, None),
        (134.621, 25.544, 1.43387),
        (-534.949, 0.12, None),  # 20
        (219.692, 14.442, 1.497),
        (-1283.075, 0.12, None),
        (146.925, 8.822, 1.497),
        (274.713, d24, None),
        (102.973, 2.0, 1.741),  # 25
        (43.232, 8.411, None),
        (-74.985, 2.003, 1.713),
        (298.042, 3.853, None),
        (-74.694, 2.006, 1.713),
        (75.517, 9.497, 1.80518),  # 30
        (-54.622, 2.002, 1.804),
        (507.842, d32, None),
        (9763.55, 4.983, 1.43875),
        (-133.252, 0.12, None),
        (444.263, 5.584, 1.43875),  # 35
        (-156.465, 0.12, None),
        (203.833, 2.0, 1.84666),
        (82.812, 10.491, 1.497),
        (-152.952, 0.12, None),
        (91.784, 7.319, 1.497),  # 40
        (-494.204, d41, None),
        (0.0, 7.101, None),
        (-58.656, 2.004, 1.72916),
        (33.508, 6.614, 1.80518),
        (-128.18, 1.872, None),  # 45
        (-44.543, 3.967, 1.80518),
        (-32.164, 4.768, 1.804),
        (206.534, 3.359, None),
        (-107.883, 13.947, 1.717),
        (-44.726, 8.024, None),  # 50
        (296.916, 5.397, 1.883),
        (75.486, 0.121, None),
        (54.479, 9.119, 1.48749),
        (-71.095, 0.277, None),
        (98.058, 5.549, 1.80809),  # 55
        (31.974, 8.31, 1.497),
        (-88.725, 0.121, None),
        (69.333, 8.769, 1.48749),
        (893.344, 0.0, None),
        (0.0, 33.0, 1.60859),  # 60
        (0.0, 13.2, 1.51633),
        (0.0, d62, None),  # 62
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
