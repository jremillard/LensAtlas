"""Camera lens, 7 elements, 147 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d7, d15
    1: (1e10, 28.65, 77.020589),
    2: (5894.5, 23.46, 82.200589),
    3: (1035.6, 1.2, 104.460589),
}


def rows(d7, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (58.699, 9.24, 1.72916),  # 1
        (347.419, 0.2, None),
        (49.145, 6.31, 1.618),
        (75.376, 6.16, None),
        (212.17, 3.0, 1.6668),  # 5
        (34.71, 8.02, None),
        (0.0, d7, None),
        (62.065, 3.93, 1.804),
        (283.42, 1.23, None),
        (-159.424, 2.5, 1.64769),  # 10
        (62.995, 4.18, None),
        (-59.068, 3.18, 1.84666),
        (-72.798, 6.13, None),
        (444.298, 5.09, 1.834),
        (-86.179, d15, None),  # 15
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
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
