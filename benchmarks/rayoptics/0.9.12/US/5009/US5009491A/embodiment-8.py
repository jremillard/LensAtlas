"""Zoom lens, 11 elements, 9.75 to 28 mm, f/1.43 to 2.11. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.49  # no value depends on it

POSITIONS = {  # d3, d8, d21
    1: (45.417, 0.748, 0.1693749),
    2: (22.21, 4.272, 0.1698461),
    3: (2.2, 13.0, 0.1698183),
}


def rows(d3, d8, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (-133.541, 1.3, 1.691),  # 1
        (19.929, 2.6, 1.80518),
        (30.973, d3, None),
        (69.591, 1.0, 1.80518),
        (20.943, 3.3, 1.691),  # 5
        (-67.18, 0.1, None),
        (24.209, 2.8, 1.691),
        (-165.783, d8, None),
        (0.0, 5.0, 1.5168),
        (0.0, 1.2, None),  # 10
        (0.0, 1.4, None),
        (7.746, 1.9, 1.805),
        (9.001, 1.15, None),
        (-114.481, 1.8, 1.7569),
        (8.137, 2.2, None),  # 15
        (-57.149, 1.6, 1.6935),
        (-16.685, 0.1, None),
        (22.56, 2.4, 1.6935),
        (-26.33, 2.0, None),
        (0.0, 8.5, 1.45851),  # 20
        (0.0, d21, None),  # 21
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
