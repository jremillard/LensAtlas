"""Zoom lens, 12 elements, 55 to 82.5 mm, f/2.5 to 2.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d22
    1: (2.0, 23.612, 12.65633),
    2: (20.893, 10.177, 12.65556),
    3: (37.086, 2.5, 12.65536),
}


def rows(d6, d11, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (1276.194, 4.0, 1.5168),  # 1
        (48.518, 9.0, None),
        (-1827.252, 4.0, 1.5168),
        (252.429, 1.0, None),
        (59.903, 6.5, 1.80518),  # 5
        (83.14, d6, None),
        (142.301, 6.0, 1.6968),
        (-125.949, 0.5, None),
        (143.769, 9.0, 1.6968),
        (-47.833, 3.0, 1.7552),  # 10
        (-643.803, d11, None),
        (33.1, 8.0, 1.84666),
        (33.554, 8.0, None),
        (-146.016, 4.0, 1.6815),
        (43.148, 15.0, None),  # 15
        (493.14, 4.0, 1.80518),
        (85.96, 15.0, 1.6968),
        (-71.017, 0.5, None),
        (93.48, 12.0, 1.6968),
        (-271.857, 5.0, None),  # 20
        (0.0, 40.0, 1.5168),
        (0.0, d22, None),  # 22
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
