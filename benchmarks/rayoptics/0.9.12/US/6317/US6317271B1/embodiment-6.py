"""Zoom lens, 13 elements, 44.3 to 84 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13, d19, d25
    1: (40.06, 5.582, 10.093, 42.584801),
    2: (15.127, 10.326, 5.348, 48.613434),
    3: (1.2, 14.374, 1.3, 56.445115),
}


def rows(d6, d13, d19, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (158.797, 1.5, 1.72916),  # 1
        (43.584, 7.719, None),
        (-163.991, 1.5, 1.618),
        (100.064, 0.2, None),
        (65.845, 4.788, 1.80518),  # 5
        (249.616, d6, None),
        (76.435, 6.716, 1.618),
        (-95.545, 0.15, None),
        (50.707, 9.247, 1.48749),
        (-63.083, 1.649, 1.80518),  # 10
        (127.349, 0.873, None),
        (52.92, 6.0, 1.7725),
        (176.499, d13, None),
        (0.0, 2.434, None),
        (-91.988, 4.0, 1.80518),  # 15
        (-41.856, 1.3, 1.48749),
        (33.484, 4.647, None),
        (-41.018, 1.3, 1.48749),
        (-620.888, d19, None),
        (142.111, 4.196, 1.72916),  # 20
        (-48.562, 0.15, None),
        (133.143, 4.437, 1.72916),
        (-53.566, 1.374, None),
        (-38.019, 1.5, 1.80518),
        (-157.708, d25, None),  # 25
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
