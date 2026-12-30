"""Zoom lens, 9 elements, 4.79 to 10.6 mm, f/1.49. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.24  # no value depends on it

POSITIONS = {  # d4, d12, d21
    1: (18.24, 1.2, 4.787053),
    2: (6.63, 3.71, 4.789449),
    3: (1.23, 6.31, 4.786135),
}


def rows(d4, d12, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (80.33, 1.06, 1.62041),  # 1
        (15.92, 3.55, None),
        (-111.71, 1.0, 1.61272),
        (23.88, d4, None),
        (38.92, 2.56, 1.80518),  # 5
        (-20.58, 0.92, None),
        (-10.93, 1.18, 1.80518),
        (29.97, 1.45, None),
        (71.64, 3.93, 1.816),
        (-12.48, 0.1, None),  # 10
        (13.15, 2.3, 1.83481),
        (35.4, d12, None),
        (0.0, 1.5, None),
        (-16.39, 2.56, 1.7552),
        (11.02, 1.18, None),  # 15
        (22.29, 3.1, 1.713),
        (-12.06, 0.1, None),
        (14.22, 2.02, 1.5168),
        (-151.52, 0.0, None),
        (0.0, 5.0, 1.5168),  # 20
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
