"""Zoom lens, 18 elements, 4.43 to 60.24 mm, f/1.63 to 2.42. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.22  # no value depends on it

POSITIONS = {  # d6, d13, d19, d35
    1: (1.0, 50.39, 2.59, 3.231873),
    2: (22.01, 22.35, 9.62, 3.246147),
    3: (30.82, 3.1, 20.06, 3.236502),
}


def rows(d6, d13, d19, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (335.06, 1.22, 1.84665),  # 1
        (48.22, 6.07, None),
        (127.48, 5.99, 1.72915),
        (-114.07, 0.1, None),
        (40.88, 7.62, 1.73465),  # 5
        (-527.12, d6, None),
        (72.63, 0.8, 1.8348),
        (14.6, 2.77, None),
        (-1990.44, 0.8, 1.834),
        (49.26, 2.87, None),  # 10
        (-14.98, 0.8, 1.80439),
        (21.99, 4.29, 1.84665),
        (-34.13, d13, None),
        (0.0, 2.0, None),
        (-281.18, 2.53, 1.67429),  # 15
        (-28.66, 0.1, None),
        (35.18, 4.73, 1.59766),
        (-18.87, 0.8, 1.84665),
        (-38.85, d19, None),
        (-22.2, 0.8, 1.79021),  # 20
        (9.6, 4.03, 1.84665),
        (43.27, 10.65, None),
        (-25.28, 0.8, 1.845),
        (21.83, 5.4, 1.51499),
        (-19.58, 1.0, None),  # 25
        (29.7, 4.99, 1.497),
        (-26.71, 0.5, None),
        (-654.09, 1.0, 1.80609),
        (19.41, 5.4, 1.497),
        (-28.79, 0.1, None),  # 30
        (37.81, 2.87, 1.72607),
        (-220.36, 5.0, None),
        (0.0, 21.0, 1.70154),
        (0.0, 6.75, 1.51633),
        (0.0, d35, None),  # 35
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
