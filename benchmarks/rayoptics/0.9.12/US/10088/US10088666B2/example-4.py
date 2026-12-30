"""Endoscope zoom objective, 7 elements, 1 to 1.28 mm, f/8.2 to 9.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d12
    1: (1.03, 0.116),
    2: (0.085, 1.062),
}


def rows(d4, d12):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.34, 1.883),  # 1
        (1.876, 0.614, None),
        (-1.361, 0.847, 1.883),
        (-1.636, d4, None),
        (0.0, 0.111, None),  # 5
        (1.592, 0.695, 1.883),
        (1.465, 0.315, None),
        (-4.358, 0.434, 1.804),
        (-1.471, 0.131, None),
        (12.713, 0.548, 1.883),  # 10
        (-1.853, 0.255, 1.95906),
        (-14.011, d12, None),
        (2.509, 0.441, 1.72916),
        (4.185, 0.618, None),
        (0.0, 0.85, 1.51407),  # 15
        (0.0, 0.255, 1.51),
        (0.0, 0.05, None),  # 17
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
