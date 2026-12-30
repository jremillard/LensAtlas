"""Zoom lens, 15 elements, 36 to 131 mm, f/4.6 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d22, d26, d28
    1: (0.851, 22.16, 5.596, 8.661, 33.404055),
    2: (15.648, 11.911, 2.973, 16.076, 36.74977),
    3: (30.339, 2.688, 3.612, 18.855, 37.04099),
}


def rows(d5, d14, d22, d26, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (180.973, 1.32, 1.80518),  # 1
        (62.658, 6.16, 1.58913),
        (-201.201, 0.2, None),
        (39.959, 4.0, 1.58913),
        (100.434, d5, None),  # 5
        (49.003, 1.2, 1.7725),
        (14.628, 5.5, None),
        (-75.848, 1.1, 1.755),
        (106.88, 0.2, None),
        (21.192, 3.5, 1.5927),  # 10
        (-79.297, 1.0, None),
        (-31.606, 1.1, 1.7725),
        (24.9, 2.5, 1.76182),
        (118.848, d14, None),
        (51.373, 1.96, 1.6968),  # 15
        (-195.181, 0.21, None),
        (19.697, 3.04, 1.6968),
        (96.517, 1.4, None),
        (-40.183, 3.9, 1.6727),
        (24.709, 1.2, None),  # 20
        (109.058, 4.4, 1.5168),
        (-23.67, d22, None),
        (40.892, 4.99, 1.54072),
        (-22.137, 2.0, None),
        (-18.975, 1.53, 1.834),  # 25
        (-79.874, d26, None),
        (-24.495, 2.49, 1.6968),
        (-37.451, d28, None),  # 28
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
