"""Zoom lens, 11 elements, 38.62 to 121.24 mm, f/4.6 to 9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d7, d9, d11, d15, d21
    1: (2.125, 1.2473, 5.2555, 2.4973, 17.7619, 9.3744),
    2: (12.0454, 2.4433, 2.8634, 3.6933, 10.8985, 27.72606),
    3: (20.473, 3.25, 1.25, 4.5, 6.1892, 45.550196),
}


def rows(d3, d7, d9, d11, d15, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (48.3855, 4.25, 1.5186),  # 1
        (-46.6249, 1.25, 1.86074),
        (-85.259, d3, None),
        (-27.499, 1.125, 1.835),
        (19.5991, 0.875, None),  # 5
        (17.8894, 2.875, 1.7552),
        (-37.2913, d7, None),
        (-22.9462, 1.125, 1.8042),
        (194.2802, d9, None),
        (210.6413, 2.125, 1.5168),  # 10
        (-20.105, d11, None),
        (0.0, 2.25, None),
        (22.2701, 3.75, 1.5186),
        (-14.3176, 1.125, 1.80458),
        (-35.2967, d15, None),  # 15
        (-924.4876, 3.375, 1.86074),
        (-26.8317, 0.129, None),
        (-55.9965, 1.25, 1.835),
        (134.1184, 4.759, None),
        (-13.5637, 1.375, 1.835),  # 20
        (-73.8073, d21, None),  # 21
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
