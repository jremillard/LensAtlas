"""Telephoto lens with image stabilizer, 12 elements, 157 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d15, d25
    1: (15.085, 49.801),
    2: (0.015, 64.8702),
}


def rows(d15, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (74.108, 7.405, 1.4931),  # 1
        (1051.381, 0.235, None),
        (43.366, 8.093, 1.4931),
        (94.712, 0.267, None),
        (42.607, 6.159, 1.72),  # 5
        (69.635, 1.538, None),
        (90.496, 4.338, 1.721),
        (27.202, 20.823, None),
        (0.0, 1.4, None),
        (226.362, 3.237, 1.7552),  # 10
        (-45.184, 2.428, 1.7106),
        (80.473, 5.568, None),
        (-166.348, 2.428, 1.58144),
        (60.769, 8.888, None),
        (0.0, d15, None),  # 15
        (57.24, 7.271, 1.48749),
        (-61.712, 0.47, None),
        (146.306, 2.874, 1.8205),
        (-1705.001, 6.401, None),
        (-38.081, 2.128, 1.8205),  # 20
        (-158.895, 10.712, None),
        (328.386, 2.471, 1.71736),
        (102.985, 3.885, None),
        (-221.097, 4.976, 1.6968),
        (-40.486, d25, None),  # 25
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
print(json.dumps(out))
