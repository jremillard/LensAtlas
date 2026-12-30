"""Zoom projection lens, 18 elements, 0.7 to 0.96 mm, f/2.7 to 3.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 21  # not given in the patent
EPD = 0.035  # no value depends on it

POSITIONS = {  # d16, d20, d23, d25, d36
    1: (0.491, 1.14, 0.292, 0.277, 0.3092269),
    2: (0.249, 0.755, 0.726, 0.47, 0.3053253),
}


def rows(d16, d20, d23, d25, d36):
    """Surfaces 1 to 36: radius (0 is flat), thickness, index."""
    return [
        (4.081, 0.25, 1.52033),  # 1
        (19.789, 0.031, None),
        (3.417, 0.156, 1.80811),
        (1.202, 0.438, None),
        (-7.628, 0.125, 1.81078),  # 5
        (1.581, 0.234, 1.85504),
        (10.496, 0.5, None),
        (1.648, 0.302, 1.48915),
        (-2.753, 0.156, 1.85504),
        (-4.91, 0.031, None),  # 10
        (3.881, 0.203, 1.51872),
        (-3.881, 0.046, None),
        (6.608, 0.062, 1.51872),
        (0.96, 0.256, None),
        (-1.249, 0.053, 1.51872),  # 15
        (1.538, d16, None),
        (0.0, 0.138, 1.77621),
        (-1.791, 0.006, None),
        (1.514, 0.103, 1.70557),
        (2.633, d20, None),  # 20
        (3.952, 0.041, 1.69417),
        (0.928, 0.127, 1.77621),
        (-3.463, d23, None),
        (1.295, 0.044, 1.81264),
        (0.863, d25, None),  # 25
        (-0.535, 0.059, 1.85504),
        (-1.359, 0.197, 1.71615),
        (-0.705, 0.006, None),
        (9.248, 0.177, 1.71615),
        (-1.753, 0.314, None),  # 30
        (2.803, 0.132, 1.81264),
        (-22.951, 0.0, None),
        (0.0, 0.719, 1.51825),
        (0.0, 0.084, None),
        (0.0, 0.094, 1.51825),  # 35
        (0.0, d36, None),  # 36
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
