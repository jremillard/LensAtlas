"""Projection zoom lens, 15 elements, 1 to 2 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d9, d12, d14, d17, d26, d30
    1: (1.026, 2.393, 0.124, 0.597, 0.03, -0.0006761985),
    2: (0.344, 1.591, 1.204, 0.159, 0.871, -0.001136868),
    3: (0.1679, 0.0204, 1.6465, 0.2621, 2.0709, -0.001664504),
}


def rows(d9, d12, d14, d17, d26, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (3.551, 0.481, 1.7292),  # 1
        (11.772, 0.008, None),
        (3.255, 0.105, 1.755),
        (1.536, 0.569, None),
        (-27.174, 0.084, 1.8052),  # 5
        (1.804, 0.448, None),
        (-3.918, 0.837, 1.8061),
        (-2.188, 0.084, 1.5163),
        (6.214, d9, None),
        (3.409, 0.084, 1.8052),  # 10
        (1.438, 0.555, 1.8),
        (-11.26, d12, None),
        (2.998, 0.232, 1.6516),
        (-31.051, d14, None),
        (0.0, 0.084, None),  # 15
        (-2.503, 0.054, 1.6259),
        (-8.194, d17, None),
        (2.459, 0.211, 1.7995),
        (1.633, 0.108, None),
        (-15.883, 0.175, 1.497),  # 20
        (-1.511, 0.082, None),
        (-0.995, 0.059, 1.7859),
        (3.62, 0.322, 1.497),
        (-1.513, 0.008, None),
        (9.298, 0.417, 1.497),  # 25
        (-1.432, d26, None),
        (7.207, 0.256, 1.618),
        (-4.484, 0.376, None),
        (0.0, 2.934, 1.5163),
        (0.0, d30, None),  # 30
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
