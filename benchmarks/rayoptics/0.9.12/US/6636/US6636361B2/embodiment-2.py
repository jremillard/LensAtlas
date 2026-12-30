"""Zoom projection lens, 12 elements, 37.3 to 44.4 mm, f/2 to 2.18. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12, d16, d21, d31
    1: (10.37, 10.04, 10.02, 0.5, 1.550497),
    2: (0.97, 10.73, 11.47, 7.76, 1.553029),
}


def rows(d6, d12, d16, d21, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (157.395, 1.6, 1.589),  # 1
        (25.163, 6.08, None),
        (-102.498, 1.5, 1.487),
        (56.881, 0.2, None),
        (39.594, 4.31, 1.783),  # 5
        (2573.684, d6, None),
        (69.32, 1.5, 1.847),
        (34.035, 0.15, None),
        (35.637, 4.48, 1.773),
        (-190.134, 0.15, None),  # 10
        (39.481, 3.02, 1.834),
        (104.382, d12, None),
        (57.105, 3.01, 1.785),
        (-55.552, 0.15, None),
        (-64.241, 0.95, 1.589),  # 15
        (21.557, d16, None),
        (-16.8, 1.54, 1.727),
        (71.163, 8.34, 1.487),
        (-24.0, 0.15, None),
        (-355.073, 5.0, 1.658),  # 20
        (-39.798, d21, None),
        (82.703, 6.07, 1.744),
        (-88.273, 10.5, None),
        (0.0, 26.0, 1.516),
        (0.0, 0.0, None),  # 25
        (0.0, 0.8, 1.76),
        (0.0, 0.0, None),
        (0.0, 0.2, 1.5),
        (0.0, 0.0, None),
        (0.0, 2.3, 1.49),  # 30
        (0.0, d31, None),  # 31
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
