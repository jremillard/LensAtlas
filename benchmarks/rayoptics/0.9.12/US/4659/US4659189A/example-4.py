"""Zoom lens, 15 elements, 101.47 to 293.81 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d14, d25
    1: (3.6893, 36.2034, 12.1346, 84.75525),
    2: (37.1073, 23.5608, 4.9682, 87.858677),
    3: (57.5893, 3.6916, 12.6964, 89.759164),
}


def rows(d6, d11, d14, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (143.204, 3.0, 1.80518),  # 1
        (86.643, 0.11, None),
        (86.669, 7.4, 1.48749),
        (-974.788, 0.2, None),
        (106.094, 5.0, 1.48749),  # 5
        (-1276.995, d6, None),
        (-264.62, 1.5, 1.6968),
        (54.277, 4.41, None),
        (-54.962, 1.5, 1.6968),
        (54.848, 3.6, 1.84666),  # 10
        (-2218.045, d11, None),
        (108.21, 7.13, 1.52301),
        (-31.252, 2.4, 1.80518),
        (-56.89, d14, None),
        (24.943, 8.5, 1.60311),  # 15
        (-258.779, 1.5, 1.7725),
        (88.017, 1.2, None),
        (39.231, 2.1, 1.834),
        (15.533, 6.8, 1.6172),
        (42.791, 5.87, None),  # 20
        (160.177, 3.5, 1.59551),
        (-41.022, 3.13, None),
        (-23.061, 1.0, 1.816),
        (24.016, 5.0, 1.5927),
        (-59.675, d25, None),  # 25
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
