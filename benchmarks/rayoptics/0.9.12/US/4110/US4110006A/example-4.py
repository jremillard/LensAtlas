"""Zoom lens, 19 elements, 150 to 600 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d14, d19, d24, d34
    1: (1.626, 42.023, 115.327, 120.0503),
    2: (99.837, 29.719, 29.419, 120.0518),
    3: (149.645, 5.242, 4.089, 120.0509),
}


def rows(d14, d19, d24, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (344.101, 8.34, 1.48749),  # 1
        (-621.384, 0.2, None),
        (145.355, 8.16, 1.48749),
        (399.767, 27.966, None),
        (1756.358, 4.61, 1.7725),  # 5
        (237.941, 4.488, None),
        (470.798, 4.49, 1.8061),
        (181.34, 40.03, None),
        (316.069, 8.15, 1.43387),
        (-354.921, 0.15, None),  # 10
        (145.135, 7.07, 1.43387),
        (465.758, 3.0, None),
        (714.028, 3.9, 1.51633),
        (336.552, d14, None),
        (-726.82, 1.5, 1.6425),  # 15
        (60.424, 8.15, None),
        (-64.422, 1.5, 1.6425),
        (64.422, 4.05, 1.80518),
        (2507.38, d19, None),
        (531.67, 4.45, 1.60311),  # 20
        (-75.621, 2.0, None),
        (122.73, 5.3, 1.48749),
        (-78.164, 1.5, 1.834),
        (0.0, d24, None),
        (158.76, 3.35, 1.48749),  # 25
        (-297.27, 0.4, None),
        (50.0, 6.5, 1.497),
        (-330.0, 2.0, 1.59551),
        (75.621, 43.2, None),
        (-256.47, 1.5, 1.53375),  # 30
        (88.509, 2.15, None),
        (181.98, 1.5, 1.79952),
        (35.701, 4.9, 1.62004),
        (-121.94, d34, None),  # 34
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
