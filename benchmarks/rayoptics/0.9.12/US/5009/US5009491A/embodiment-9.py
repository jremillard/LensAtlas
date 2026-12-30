"""Zoom lens, 10 elements, 9.75 to 28 mm, f/1.43 to 2.19. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.49  # no value depends on it

POSITIONS = {  # d3, d8, d19
    1: (40.195, 0.837, 0.2813989),
    2: (19.792, 7.069, 0.2813118),
    3: (2.2, 22.5, 0.2810773),
}


def rows(d3, d8, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (-192.77, 1.3, 1.6935),  # 1
        (16.973, 3.2, 1.80518),
        (29.745, d3, None),
        (108.645, 1.0, 1.80518),
        (20.936, 2.9, 1.6935),  # 5
        (-127.41, 0.1, None),
        (30.443, 2.5, 1.6935),
        (-78.08, d8, None),
        (0.0, 5.0, 1.5168),
        (0.0, 1.2, None),  # 10
        (0.0, 1.4, None),
        (7.367, 2.5, 1.805),
        (11.37, 1.0, None),
        (73.341, 1.8, 1.7569),
        (5.816, 2.2, None),  # 15
        (14.02, 2.6, 1.6935),
        (-16.388, 2.0, None),
        (0.0, 8.5, 1.45851),
        (0.0, d19, None),  # 19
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
