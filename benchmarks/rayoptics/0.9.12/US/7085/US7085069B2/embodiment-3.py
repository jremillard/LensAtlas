"""Television zoom lens, 32 elements, 6.77706 to 175.7233 mm, f/1.57 to 2.307. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 42
EPD = 0.34  # no value depends on it

POSITIONS = {  # d24, d32, d41, d62
    1: (3.88146, 163.80373, 2.65069, 13.91076),
    2: (94.50033, 2.98949, 72.84605, 13.90315),
}


def rows(d24, d32, d41, d62):
    """Surfaces 1 to 62: radius (0 is flat), thickness, index."""
    return [
        (663.43, 4.3, 1.78909),  # 1
        (113.178, 33.175, None),
        (-884.049, 4.1, 1.77479),
        (2879.081, 11.487, None),
        (-317.244, 3.8, 1.76225),  # 5
        (477.916, 1.0, None),
        (276.954, 13.745, 1.80518),
        (-1760.549, 2.28, None),
        (-1684.105, 3.6, 1.80518),
        (474.786, 1.998, None),  # 10
        (538.002, 20.152, 1.43875),
        (-237.228, 0.12, None),
        (-3293.409, 11.365, 1.43875),
        (-262.052, 33.449, None),
        (407.078, 18.141, 1.43387),  # 15
        (-264.073, 0.12, None),
        (156.151, 3.8, 1.74604),
        (107.932, 1.488, None),
        (109.81, 25.657, 1.43387),
        (5838.653, 0.12, None),  # 20
        (291.412, 14.032, 1.497),
        (-641.919, 0.12, None),
        (126.792, 8.824, 1.497),
        (208.744, d24, None),
        (118.288, 2.0, 1.741),  # 25
        (42.509, 8.481, None),
        (-74.447, 2.002, 1.713),
        (191.291, 4.027, None),
        (-82.036, 2.012, 1.713),
        (87.772, 9.813, 1.80518),  # 30
        (-48.517, 2.0, 1.804),
        (1159.925, d32, None),
        (3332.056, 4.784, 1.43875),
        (-143.5, 0.12, None),
        (425.602, 5.436, 1.43875),  # 35
        (-167.519, 0.12, None),
        (183.537, 2.0, 1.84666),
        (80.624, 10.681, 1.497),
        (-162.651, 0.12, None),
        (96.547, 7.236, 1.497),  # 40
        (-445.458, d41, None),
        (0.0, 7.371, None),
        (-60.087, 2.007, 1.72916),
        (32.775, 6.548, 1.80518),
        (-119.966, 1.89, None),  # 45
        (-45.158, 3.82, 1.80518),
        (-31.786, 4.712, 1.804),
        (211.565, 3.359, None),
        (-105.457, 13.875, 1.717),
        (-46.071, 8.069, None),  # 50
        (243.134, 5.327, 1.883),
        (83.411, 0.123, None),
        (56.356, 9.032, 1.48749),
        (-72.463, 0.225, None),
        (122.218, 5.347, 1.80809),  # 55
        (31.416, 8.949, 1.497),
        (-88.223, 0.12, None),
        (66.877, 8.505, 1.48749),
        (-68034.236, 0.0, None),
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
