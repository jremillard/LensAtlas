"""Zoom lens, 10 elements, 30.8 to 68.504 mm, f/4.1 to 9.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d12, d18
    1: (11.7446, 3.919817),
    2: (5.8622, 18.167468),
    3: (1.485, 41.749574),
}


def rows(d12, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (22.677, 3.3, 1.77279),  # 1
        (32.535, 2.6, None),
        (-34.947, 2.0, 1.84042),
        (11.428, 8.6, 1.58144),
        (-54.425, 0.6, None),  # 5
        (29.087, 2.4, 1.77279),
        (0.0, 0.5, None),
        (0.0, 3.6, 1.54739),
        (-10.707, 1.7, 1.86074),
        (-16.676, 2.62, None),  # 10
        (0.0, 1.2, 1.7495),
        (-98.185, d12, None),
        (-19.316, 3.3, 1.79668),
        (-13.297, 2.5, None),
        (-12.755, 1.2, 1.80411),  # 15
        (-26.0, 3.6, None),
        (-13.0, 1.3, 1.62041),
        (-38.074, d18, None),  # 18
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
