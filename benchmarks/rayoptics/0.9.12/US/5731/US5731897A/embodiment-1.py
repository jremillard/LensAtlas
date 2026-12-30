"""Zoom lens, 16 elements, 70 to 243 mm, f/3.53 to 4.62. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 24
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d16, d29
    1: (1.27175, 28.92918, 3.20306, 38.381884),
    2: (49.96125, 0.79038, 6.99716, 62.727169),
}


def rows(d5, d11, d16, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (183.627, 1.7, 1.749501),  # 1
        (69.3402, 8.5, 1.48749),
        (-613.5196, 0.2, None),
        (84.413, 8.0, 1.48749),
        (-360.3271, d5, None),  # 5
        (-236.6212, 2.3, 1.69895),
        (-91.7589, 0.9, 1.796681),
        (45.4981, 5.7, None),
        (-35.4354, 0.9, 1.58913),
        (69.9837, 4.0, 1.90837),  # 10
        (-259.3143, d11, None),
        (188.532, 3.8, 1.531721),
        (-97.052, 0.2, None),
        (85.959, 6.8, 1.4645),
        (-46.9977, 1.5, 1.79504),  # 15
        (-165.4817, d16, None),
        (63.828, 6.5, 1.620409),
        (-58.017, 1.0, 1.69911),
        (-157.4591, 3.9, None),
        (-258.2621, 3.2, 1.595071),  # 20
        (-79.1374, 1.4, None),
        (-75.941, 1.6, 1.772789),
        (-268.2117, 5.0, None),
        (0.0, 25.0, None),
        (0.0, 20.0, None),  # 25
        (-23.1618, 2.3, 1.744),
        (-33.7082, 0.1, None),
        (60.8316, 2.8, 1.648311),
        (94.4248, d29, None),  # 29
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
