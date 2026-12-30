"""Zoom lens, 11 elements, 70 to 199.9 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d19
    1: (0.5, 71.45, 51.05168),
    2: (15.31, 35.97, 49.01216),
    3: (20.5, 0.5, 45.89431),
}


def rows(d5, d10, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (78.89, 3.5, 1.805),  # 1
        (42.1, 9.0, 1.665),
        (6349.49, 0.35, None),
        (74.28, 6.0, 1.482),
        (-2197.53, d5, None),  # 5
        (-277.73, 2.0, 1.785),
        (48.38, 4.8, None),
        (-100.61, 2.0, 1.745),
        (28.54, 4.0, 1.817),
        (201.69, d10, None),  # 10
        (80.69, 3.5, 1.487),
        (-195.77, 0.2, None),
        (32.44, 6.5, 1.487),
        (-90.94, 1.5, 1.793),
        (212.82, 32.94, None),  # 15
        (225.23, 5.0, 1.805),
        (-131.05, 8.02, None),
        (-24.27, 2.0, 1.809),
        (-55.49, d19, None),  # 19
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
