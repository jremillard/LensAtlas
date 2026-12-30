"""Zoom lens, 15 elements, 11.7 to 70 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.58  # no value depends on it

POSITIONS = {  # d5, d10, d12, d28
    1: (1.102, 26.295, 4.838, 18.0047),
    2: (16.661, 7.823, 7.752, 18.00473),
    3: (26.364, 4.649, 1.223, 18.00546),
}


def rows(d5, d10, d12, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (95.969, 2.0, 1.80518),  # 1
        (42.137, 9.5, 1.58913),
        (-236.278, 0.2, None),
        (36.43, 7.24, 1.62041),
        (153.403, d5, None),  # 5
        (130.783, 0.9, 1.6968),
        (14.512, 4.3, None),
        (-24.715, 0.8, 1.713),
        (18.148, 3.15, 1.80518),
        (708.241, d10, None),  # 10
        (-19.249, 0.95, 1.5168),
        (-87.813, d12, None),
        (-89.944, 2.7, 1.6968),
        (-26.622, 0.2, None),
        (80.9, 2.55, 1.5168),  # 15
        (-93.8, 4.21, None),
        (20.849, 4.35, 1.5168),
        (-525.358, 0.3, None),
        (43.451, 2.3, 1.5168),
        (97.437, 1.55, None),  # 20
        (-52.369, 1.1, 1.84666),
        (860.979, 10.1, None),
        (-629.382, 1.03, 1.80518),
        (20.264, 2.95, None),
        (48.438, 2.8, 1.6968),  # 25
        (-27.94, 0.15, None),
        (18.516, 2.23, 1.6968),
        (41.719, d28, None),  # 28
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
