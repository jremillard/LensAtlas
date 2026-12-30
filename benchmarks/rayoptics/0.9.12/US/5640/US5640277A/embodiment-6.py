"""Camera lens, 10 elements, 85 mm, f/1.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d7, d17
    1: (1e10, 17.5995, 1.0998),
    2: (838.12, 7.1687, 11.5306),
}


def rows(d7, d17):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (54.1623, 3.0, 1.7495),  # 1
        (44.5124, 12.0, 1.6935),
        (303.3092, 0.2, None),
        (41.1365, 6.6, 1.80411),
        (62.6437, 4.0, None),  # 5
        (117.4447, 2.4, 1.71736),
        (29.0175, d7, None),
        (49.1261, 4.9, 1.80454),
        (429.6161, 2.3, None),
        (-72.2781, 2.2, 1.64831),  # 10
        (46.1243, 4.2, None),
        (0.0, 3.4, None),
        (-64.7161, 2.0, 1.6727),
        (53.4446, 9.0, 1.86994),
        (-58.3755, 0.2, None),  # 15
        (105.647, 3.4, 1.80411),
        (-269.3714, d17, None),
        (-263.6411, 1.8, 1.77279),
        (-217.5969, 38.1198, None),  # 19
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
