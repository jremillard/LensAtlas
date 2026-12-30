"""Zoom projection lens, 12 elements, 1 to 1.37 mm, f/2.7 to 3.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 11  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d10, d13, d15, d26
    1: (0.491, 1.14, 0.292, 0.277, 0.305757),
    2: (0.249, 0.755, 0.726, 0.47, 0.298857),
}


def rows(d6, d10, d13, d15, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (3.881, 0.203, 1.51872),  # 1
        (-3.881, 0.046, None),
        (6.608, 0.062, 1.51872),
        (0.96, 0.256, None),
        (-1.249, 0.053, 1.51872),  # 5
        (1.538, d6, None),
        (0.0, 0.138, 1.77621),
        (-1.791, 0.006, None),
        (1.514, 0.103, 1.70557),
        (2.633, d10, None),  # 10
        (3.952, 0.041, 1.69417),
        (0.928, 0.127, 1.77621),
        (-3.463, d13, None),
        (1.295, 0.044, 1.81264),
        (0.863, d15, None),  # 15
        (-0.535, 0.059, 1.85504),
        (-1.359, 0.197, 1.71615),
        (-0.705, 0.006, None),
        (9.248, 0.177, 1.71615),
        (-1.753, 0.314, None),  # 20
        (2.803, 0.132, 1.81264),
        (-22.951, 0.0, None),
        (0.0, 0.719, 1.51825),
        (0.0, 0.084, None),
        (0.0, 0.094, 1.51825),  # 25
        (0.0, d26, None),  # 26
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
