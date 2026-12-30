"""Zoom lens, 14 elements, 51.63 to 108.42 mm, f/3.65 to 4.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d21, d24
    1: (53.6074, 3.1963, 60.021969),
    2: (2.9813, 36.2025, 77.403968),
}


def rows(d9, d21, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (61.1354, 3.0, 1.805),  # 1
        (38.4668, 10.141, None),
        (102.1953, 3.0, 1.805),
        (48.7562, 10.2747, None),
        (-235.5113, 3.0, 1.805),  # 5
        (93.7017, 6.2633, 1.80497),
        (-588.61, 0.1, None),
        (50.9462, 5.9455, 1.49001),
        (110.8892, d9, None),
        (91.6947, 4.2861, 1.497),  # 10
        (-112.4358, 0.1, None),
        (41.906, 6.4765, 1.805),
        (422.9249, 2.2218, 1.60591),
        (22.6447, 7.1568, 1.497),
        (-317.8376, 2.7, None),  # 15
        (0.0, 2.0, None),
        (-70.8604, 3.3671, 1.80499),
        (-29.3579, 11.2852, 1.805),
        (40.2511, 1.8051, None),
        (-577.6538, 3.2107, 1.58369),  # 20
        (-37.1108, d21, None),
        (-39.4273, 2.0, 1.5472),
        (149.9025, 8.7019, 1.72085),
        (-47.8278, d24, None),  # 24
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
