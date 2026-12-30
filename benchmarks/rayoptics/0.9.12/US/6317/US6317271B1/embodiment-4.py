"""Zoom lens, 13 elements, 46 to 88 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13, d19, d25
    1: (38.722, 7.343, 13.82, 45.408318),
    2: (16.525, 12.688, 8.475, 50.753758),
    3: (1.2, 19.863, 1.3, 57.928787),
}


def rows(d6, d13, d19, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (149.635, 1.5, 1.6968),  # 1
        (42.832, 7.527, None),
        (-187.781, 1.5, 1.618),
        (86.15, 0.2, None),
        (62.452, 4.72, 1.80518),  # 5
        (204.628, d6, None),
        (92.523, 5.5, 1.618),
        (-92.523, 0.15, None),
        (43.774, 8.153, 1.48749),
        (-79.213, 1.5, 1.80518),  # 10
        (114.512, 1.38, None),
        (61.155, 6.0, 1.72916),
        (199.458, d13, None),
        (0.0, 2.656, None),
        (-57.453, 2.5, 1.80518),  # 15
        (-33.938, 1.3, 1.48749),
        (40.594, 2.56, None),
        (-91.679, 1.3, 1.48749),
        (1925.707, d19, None),
        (112.455, 3.865, 1.72916),  # 20
        (-51.275, 0.15, None),
        (101.415, 4.029, 1.72916),
        (-58.754, 0.719, None),
        (-41.738, 1.5, 1.71736),
        (227.819, d25, None),  # 25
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
