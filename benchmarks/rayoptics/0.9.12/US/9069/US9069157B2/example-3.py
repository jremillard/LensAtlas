"""Projection zoom lens, 14 elements, 1 to 1.945 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d9, d11, d16, d28
    1: (0.1125, 0.1318, 0.8351, 0.1063, -0.0002338679),
    2: (0.4509, 0.1296, 0.4529, 0.1522, -0.000130253),
    3: (0.8811, 0.1577, 0.0444, 0.1024, -5.04153e-05),
}


def rows(d5, d9, d11, d16, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (2.1105, 0.048, 1.8061),  # 1
        (1.031, 0.192, 1.48749),
        (5.3884, 0.0047, None),
        (1.0437, 0.1707, 1.48749),
        (3.9438, d5, None),  # 5
        (3.3063, 0.0387, 1.713),
        (0.8851, 0.0896, None),
        (-1.7294, 0.0387, 1.56732),
        (0.8397, d9, None),
        (1.2683, 0.0747, 1.80518),  # 10
        (11.6863, d11, None),
        (1.1066, 0.0372, 1.69895),
        (0.7308, 0.1374, 1.48749),
        (-1.1791, 0.0047, None),
        (1.2652, 0.0572, 1.48749),  # 15
        (9.4136, d16, None),
        (-1.3734, 0.0387, 1.7432),
        (-5.1033, 0.0142, None),
        (0.5858, 0.0697, 1.713),
        (1.1146, 0.1195, None),  # 20
        (0.6654, 0.1178, 1.69895),
        (0.3994, 0.0865, None),
        (1.8913, 0.0387, 1.64769),
        (0.3963, 0.0647, None),
        (0.5123, 0.0697, 1.60311),  # 25
        (-4.2626, 0.6789, None),
        (0.0, 0.0465, 1.50847),
        (0.0, d28, None),  # 28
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
