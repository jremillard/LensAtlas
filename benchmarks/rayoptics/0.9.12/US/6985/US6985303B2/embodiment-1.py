"""Zoom lens, 17 elements, 4.45 to 60.51 mm, f/1.66 to 2.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.22  # no value depends on it

POSITIONS = {  # d6, d13, d19, d34
    1: (1.0, 52.65, 2.59, 3.254665),
    2: (22.43, 24.33, 9.48, 3.265247),
    3: (31.25, 5.69, 19.3, 3.265059),
}


def rows(d6, d13, d19, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (210.4, 1.22, 1.845),  # 1
        (46.04, 5.45, None),
        (56.92, 7.8, 1.70694),
        (-154.78, 0.1, None),
        (43.78, 5.92, 1.79285),  # 5
        (212.72, d6, None),
        (52.52, 0.8, 1.845),
        (14.05, 2.22, None),
        (94.02, 0.8, 1.845),
        (25.92, 2.74, None),  # 10
        (-15.78, 1.94, 1.8449),
        (11.73, 10.0, 1.82955),
        (-51.3, d13, None),
        (0.0, 2.0, None),
        (-357.8, 5.43, 1.69904),  # 15
        (-14.38, 0.8, 1.84499),
        (-25.15, 0.1, None),
        (38.46, 2.99, 1.80879),
        (-5893.54, d19, None),
        (-29.39, 0.8, 1.84408),  # 20
        (11.14, 5.21, 1.84499),
        (130.82, 8.66, None),
        (-496.01, 1.0, 1.84499),
        (32.87, 1.48, None),
        (23.83, 4.87, 1.49),  # 25
        (-32.35, 0.1, None),
        (151.67, 1.0, 1.84499),
        (16.6, 5.61, 1.49005),
        (-28.17, 0.0, None),
        (41.88, 3.67, 1.58174),  # 30
        (-45.78, 5.0, None),
        (0.0, 21.0, 1.70154),
        (0.0, 6.75, 1.51633),
        (0.0, d34, None),  # 34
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
