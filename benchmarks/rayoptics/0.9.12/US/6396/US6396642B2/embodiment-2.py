"""Zoom lens, 9 elements, 3.12 to 7.93 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.16  # no value depends on it

POSITIONS = {  # d4, d12, d21
    1: (17.12, 0.96, 7.002391),
    2: (8.26, 8.6, 6.996634),
    3: (2.64, 20.81, 7.000649),
}


def rows(d4, d12, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (31.42, 1.0, 1.755),  # 1
        (11.64, 4.67, None),
        (162.05, 1.0, 1.755),
        (15.07, d4, None),
        (-250.26, 2.26, 1.84666),  # 5
        (-18.7, 2.34, None),
        (-7.62, 1.82, 1.834),
        (47.63, 0.4, None),
        (3407.97, 4.23, 1.755),
        (-12.52, 0.1, None),  # 10
        (54.92, 4.33, 1.62041),
        (-15.13, d12, None),
        (0.0, 4.83, None),
        (-13.07, 0.8, 1.84666),
        (15.69, 0.65, None),  # 15
        (22.48, 2.68, 1.816),
        (-13.7, 0.1, None),
        (12.93, 3.61, 1.755),
        (-294.01, 0.0, None),
        (0.0, 5.0, 1.51633),  # 20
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
