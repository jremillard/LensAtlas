"""Camera lens, 9 elements, 25 mm, f/1.81. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d14
    1: (1e10, 2.5),
    2: (248.57, 5.55389),
    3: (123.74, 8.60778),
}


def rows(d14):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (79.608, 1.4, 1.62004),  # 1
        (17.839, 6.04, None),
        (27.398, 4.36, 1.83481),
        (-52.201, 0.2, None),
        (17.177, 4.52, 1.834),  # 5
        (24.578, 1.59, None),
        (992.053, 1.0, 1.64769),
        (12.832, 3.0, None),
        (0.0, 3.5, None),
        (-25.329, 1.74, 1.74077),  # 10
        (20.762, 8.0, 1.6968),
        (-23.76, 0.51, None),
        (38.272, 3.59, 1.788),
        (-68.615, d14, None),
        (49.937, 1.25, 1.64769),  # 15
        (17.564, 0.64, None),
        (22.309, 3.36, 1.788),
        (120.682, 12.55, None),
        (0.0, 0.75, 1.51633),
        (0.0, 1.0, None),  # 20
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
