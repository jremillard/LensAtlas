"""Camera lens, 9 elements, 100 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d8, d17
    1: (1e10, 21.1, 44.057273),
    2: (976.25, 9.95, 55.207273),
}


def rows(d8, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (59.318, 10.33, 1.757),  # 1
        (142.77, 0.23, None),
        (77.863, 6.05, 1.6935),
        (150.243, 0.48, None),
        (49.552, 6.08, 1.6935),  # 5
        (65.025, 6.11, None),
        (152.087, 2.33, 1.7847),
        (33.363, d8, None),
        (71.275, 5.66, 1.7725),
        (11461.308, 6.94, None),  # 10
        (-50.13, 4.55, 1.6727),
        (82.006, 4.52, None),
        (-92.026, 2.33, 1.6727),
        (55.236, 11.45, 1.834),
        (-52.841, 0.12, None),  # 15
        (95.443, 4.74, 1.8061),
        (-785.494, d17, None),  # 17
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
