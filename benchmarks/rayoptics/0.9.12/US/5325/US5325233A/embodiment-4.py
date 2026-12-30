"""Zoom lens, 12 elements, 82 to 196 mm, f/4.6 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9, d13, d18, d22
    1: (1.4756, 10.6218, 17.0111, 23.9488, 42.127126),
    2: (18.5672, 11.4764, 7.9263, 15.0875, 59.220632),
    3: (34.308, 13.9052, 3.0814, 1.7628, 74.963202),
}


def rows(d5, d9, d13, d18, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (114.67, 3.0, 1.5168),  # 1
        (506.941, 0.1, None),
        (52.669, 2.0, 1.80518),
        (35.719, 5.5, 1.5168),
        (-1600.095, d5, None),  # 5
        (-376.167, 1.5, 1.7481),
        (22.853, 1.0, None),
        (23.243, 3.0, 1.68893),
        (61.485, d9, None),
        (-29.889, 1.5, 1.79631),  # 10
        (-170.288, 0.5, None),
        (0.0, 2.0, 1.80458),
        (-68.957, d13, None),
        (183.64, 3.5, 1.56384),
        (-37.143, 0.2, None),  # 15
        (56.506, 5.0, 1.6228),
        (-25.791, 1.7, 1.79504),
        (-180.105, d18, None),
        (75.787, 3.0, 1.69911),
        (-75.959, 1.5, None),  # 20
        (-76.242, 1.5, 1.77279),
        (26.698, d22, None),  # 22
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
