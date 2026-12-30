"""Zoom projection lens, 19 elements, 0.6 to 0.82 mm, f/2.7 to 3.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 23  # not given in the patent
EPD = 0.03  # no value depends on it

POSITIONS = {  # d18, d22, d25, d27, d38
    1: (0.491, 1.14, 0.292, 0.277, 0.310313),
    2: (0.249, 0.755, 0.726, 0.47, 0.307348),
}


def rows(d18, d22, d25, d27, d38):
    """Surfaces 1 to 38: radius (0 is flat), thickness, index."""
    return [
        (8.097, 0.265, 1.52033),  # 1
        (292.804, 0.114, None),
        (2.543, 0.167, 1.80811),
        (1.358, 0.409, None),
        (3.931, 0.156, 1.69979),  # 5
        (2.056, 0.35, None),
        (-3.874, 0.235, 1.81078),
        (1.703, 0.36, 1.85504),
        (-17.878, 0.537, None),
        (1.825, 0.373, 1.48915),  # 10
        (-2.007, 0.158, 1.85504),
        (-3.945, 0.081, None),
        (3.881, 0.203, 1.51872),
        (-3.881, 0.046, None),
        (6.608, 0.062, 1.51872),  # 15
        (0.96, 0.256, None),
        (-1.249, 0.053, 1.51872),
        (1.538, d18, None),
        (0.0, 0.138, 1.77621),
        (-1.791, 0.006, None),  # 20
        (1.514, 0.103, 1.70557),
        (2.633, d22, None),
        (3.952, 0.041, 1.69417),
        (0.928, 0.127, 1.77621),
        (-3.463, d25, None),  # 25
        (1.295, 0.044, 1.81264),
        (0.863, d27, None),
        (-0.535, 0.059, 1.85504),
        (-1.359, 0.197, 1.71615),
        (-0.705, 0.006, None),  # 30
        (9.248, 0.177, 1.71615),
        (-1.753, 0.314, None),
        (2.803, 0.132, 1.81264),
        (-22.951, 0.0, None),
        (0.0, 0.719, 1.51825),  # 35
        (0.0, 0.084, None),
        (0.0, 0.094, 1.51825),
        (0.0, d38, None),  # 38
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
