"""Zoom lens, 9 elements, 3.08 to 7.84 mm, f/1.36 to 1.46. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.15  # no value depends on it

POSITIONS = {  # d4, d12, d21
    1: (19.12, 1.2, 4.766237),
    2: (9.18, 5.43, 4.76614),
    3: (2.95, 12.18, 4.764808),
}


def rows(d4, d12, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (39.35, 1.07, 1.62041),  # 1
        (11.08, 4.46, None),
        (63.39, 1.01, 1.7432),
        (11.69, d4, None),
        (34.72, 3.07, 1.84666),  # 5
        (-20.86, 3.43, None),
        (-8.79, 0.78, 1.84666),
        (72.37, 0.27, None),
        (443020.91, 3.79, 1.7432),
        (-12.03, 0.13, None),  # 10
        (88.03, 3.67, 1.8061),
        (-16.79, d12, None),
        (0.0, 2.21, None),
        (-7.78, 2.14, 1.84666),
        (19.4, 0.22, None),  # 15
        (33.85, 3.6, 1.7432),
        (-9.51, 0.09, None),
        (12.27, 2.79, 1.7432),
        (-42.03, 0.0, None),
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
