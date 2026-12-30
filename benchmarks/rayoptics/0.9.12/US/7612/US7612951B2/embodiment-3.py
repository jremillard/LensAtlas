"""Zoom projection lens, 17 elements, 64.97 to 129.9 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12, d16, d17, d33, d39
    1: (22.616, 53.826, 8.238, 15.111, 2.0, 0.5715615),
    2: (53.922, 22.285, 5.395, 7.341, 12.851, 0.5280096),
    3: (76.168, 2.0, 3.939, 2.087, 17.602, 0.5456287),
}


def rows(d6, d12, d16, d17, d33, d39):
    """Surfaces 1 to 39: radius (0 is flat), thickness, index."""
    return [
        (249.283, 5.0, 1.64769),  # 1
        (108.596, 2.324, None),
        (111.49, 11.725, 1.60311),
        (6391.41, 0.2, None),
        (328.894, 5.169, 1.497),  # 5
        (-1497.14, d6, None),
        (-614.307, 3.5, 1.48749),
        (63.742, 10.105, None),
        (-112.618, 2.5, 1.48749),
        (109.01, 2.0, None),  # 10
        (94.557, 3.51, 1.7552),
        (295.388, d12, None),
        (103.051, 5.731, 1.834),
        (-166.352, 3.236, None),
        (-98.95, 2.0, 1.64769),  # 15
        (138.517, d16, None),
        (0.0, d17, None),
        (-2693.603, 2.5, 1.5168),
        (69.013, 2.0, None),
        (58.185, 10.291, 1.497),  # 20
        (-124.136, 2.437, None),
        (96.604, 5.77, 1.497),
        (-539.849, 3.371, None),
        (32.815, 10.449, 1.497),
        (1408.193, 3.169, None),  # 25
        (-253.779, 3.0, 1.58144),
        (25.538, 21.57, None),
        (-27.133, 2.5, 1.5168),
        (153.927, 2.0, None),
        (150.267, 11.413, 1.497),  # 30
        (-39.989, 0.2, None),
        (-4350.096, 6.384, 1.497),
        (-63.182, d33, None),
        (77.494, 5.45, 1.497),
        (-55679.289, 19.0, None),  # 35
        (0.0, 36.0, 1.56883),
        (0.0, 5.0, None),
        (0.0, 3.0, 1.48749),
        (0.0, d39, None),  # 39
    ]


def build(table, distance=1e10, front=1.0):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    sm.gaps[0].medium = ConstantIndex(front, "front")
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


out = {}
table = rows(*POSITIONS[1])
out["f_34_35"] = focal_length(build(table[33:35]))
print(json.dumps(out))
