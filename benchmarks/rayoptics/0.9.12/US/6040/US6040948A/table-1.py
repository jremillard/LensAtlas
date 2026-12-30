"""Zoom lens, 10 elements, 100 to 153.8 mm, f/4.63 to 7.13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d13, d21
    1: (3.1, 22.26, 19.109662),
    2: (5.31, 2.19, 72.424624),
}


def rows(d10, d13, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (51.7343, 4.17, 1.75281),  # 1
        (94.0155, 4.73, None),
        (-64.4647, 2.66, 1.70465),
        (283.7263, 9.51, None),
        (-280.7411, 4.07, 1.51047),  # 5
        (-109.3292, 0.18, None),
        (55.503, 1.98, 1.64465),
        (32.1745, 0.29, None),
        (35.5499, 7.79, 1.48951),
        (-66.8, d10, None),  # 10
        (0.0, 5.7, None),
        (177.0088, 9.31, 1.64796),
        (-1922.5486, d13, None),
        (-111.1019, 9.2, 1.49383),
        (-36.7569, 4.68, None),  # 15
        (-38.2637, 3.1, 1.49835),
        (-162.2179, 8.32, None),
        (-38.5418, 4.16, 1.80501),
        (-155.5066, 0.22, None),
        (-147.5118, 4.71, 1.80144),  # 20
        (-110.6366, d21, None),  # 21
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
