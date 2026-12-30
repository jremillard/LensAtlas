"""Zoom lens, 7 elements, 36 to 77.6 mm, f/4.1 to 5.94. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14
    1: (25.7478, 48.3308),
    2: (12.7973, 59.8423),
    3: (0.9535, 82.536),
}


def rows(d6, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (48.75, 1.6, 1.79668),  # 1
        (18.57, 6.0, None),
        (-198.59, 1.5, 1.79668),
        (49.752, 1.8, None),
        (32.337, 3.5, 1.79504),  # 5
        (264.002, d6, None),
        (25.468, 3.1, 1.62041),
        (-95.801, 1.8, None),
        (18.85, 3.5, 1.58913),
        (317.323, 0.7, None),  # 10
        (-76.224, 3.7, 1.80384),
        (15.61, 5.9, None),
        (-436.925, 2.0, 1.62041),
        (-29.606, d14, None),  # 14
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
