"""Camera lens, 9 elements, 100.18 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d11
    1: (1e10, 2.5),
    2: (143.4, 48.587),
}


def rows(d11):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (64.764, 4.3, 1.7859),  # 1
        (473.491, 4.773, None),
        (31.18, 4.8, 1.8061),
        (75.635, 1.8, None),
        (152.788, 1.5, 1.80518),  # 5
        (25.817, 11.674, None),
        (-24.386, 1.8, 1.74),
        (-83.74, 4.5, 1.8061),
        (-32.411, 0.15, None),
        (250.715, 4.602, 1.72),  # 10
        (-54.589, d11, None),
        (-906.318, 3.701, 1.80518),
        (-67.189, 5.356, None),
        (-51.897, 1.5, 1.8061),
        (47.12, 10.398, None),  # 15
        (50.044, 5.428, 1.51633),
        (-466.238, 45.515621, None),  # 17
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
