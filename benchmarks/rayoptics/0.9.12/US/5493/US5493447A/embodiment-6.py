"""Zoom lens, 10 elements, 39 to 107 mm, f/4.4 to 8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d6, d12, d18
    1: (2.8416, 5.3485, 13.555, 9.9222),
    2: (12.8848, 2.7058, 6.1545, 27.536),
    3: (19.3321, 1.0051, 1.4079, 46.8552),
}


def rows(d3, d6, d12, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (25.5562, 1.3, 1.80518),  # 1
        (18.1629, 3.0, 1.62041),
        (79.5064, d3, None),
        (-22.1277, 1.0, 1.77279),
        (12.4827, 2.5, 1.75692),  # 5
        (10327.071, d6, None),
        (0.0, 1.0, None),
        (84.0662, 2.0, 1.58913),
        (-33.9478, 0.1, None),
        (48.8731, 3.0, 1.5186),  # 10
        (-11.3722, 1.0, 1.78472),
        (-19.5932, d12, None),
        (-40.2371, 2.6, 1.78472),
        (-19.7127, 1.3, None),
        (-28.3502, 1.3, 1.713),  # 15
        (-115.0414, 4.0, None),
        (-14.6652, 1.2, 1.713),
        (-92.2345, d18, None),  # 18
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
