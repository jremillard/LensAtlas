"""Zoom lens, 18 elements, 4.43 to 60.25 mm, f/1.63 to 2.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.22  # no value depends on it

POSITIONS = {  # d6, d13, d19, d35
    1: (1.0, 50.4, 2.57, 8.25837),
    2: (21.57, 22.56, 9.84, 8.268908),
    3: (30.15, 3.23, 20.59, 8.277722),
}


def rows(d6, d13, d19, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (406.72, 1.22, 1.84665),  # 1
        (48.01, 5.74, None),
        (127.13, 6.1, 1.72916),
        (-110.25, 0.1, None),
        (40.92, 7.62, 1.755),  # 5
        (-510.03, d6, None),
        (73.64, 0.8, 1.83481),
        (15.19, 2.78, None),
        (-327.65, 0.8, 1.834),
        (46.55, 2.89, None),  # 10
        (-15.28, 0.8, 1.7859),
        (21.88, 4.32, 1.80517),
        (-33.32, d13, None),
        (0.0, 2.0, None),
        (-289.59, 2.53, 1.64417),  # 15
        (-28.69, 0.1, None),
        (35.36, 4.78, 1.58804),
        (-18.63, 0.8, 1.84665),
        (-36.89, d19, None),
        (-22.23, 0.8, 1.7725),  # 20
        (10.0, 3.93, 1.84665),
        (40.98, 11.05, None),
        (-25.79, 0.8, 1.845),
        (22.75, 5.35, 1.51499),
        (-19.8, 1.0, None),  # 25
        (29.6, 4.88, 1.497),
        (-28.56, 0.5, None),
        (-921.11, 1.0, 1.8061),
        (19.66, 5.36, 1.497),
        (-28.94, 0.1, None),  # 30
        (37.0, 2.86, 1.73253),
        (-265.48, 0.0, None),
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
