"""Zoom lens, 13 elements, 36 to 97 mm, f/3.4 to 4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d24
    1: (1.39, 24.6, 55.567302),
    2: (8.77, 17.22, 61.202494),
    3: (22.2, 3.79, 71.685441),
}


def rows(d5, d11, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (75.447, 2.0, 1.80518),  # 1
        (42.735, 11.51, 1.6968),
        (12975.874, 0.22, None),
        (65.482, 4.0, 1.6968),
        (112.566, d5, None),  # 5
        (150.089, 1.7, 1.83481),
        (23.526, 5.25, None),
        (-56.15, 1.39, 1.6968),
        (20.948, 1.92, None),
        (25.599, 3.2, 1.80518),  # 10
        (247.455, d11, None),
        (-55.704, 2.21, 1.51454),
        (-45.072, 0.28, None),
        (153.54, 2.42, 1.60342),
        (-76.018, 0.1, None),  # 15
        (23.185, 3.51, 1.8061),
        (274.654, 1.4, None),
        (-86.426, 2.0, 1.80518),
        (33.439, 4.77, None),
        (153.931, 1.17, 1.8061),  # 20
        (20.126, 5.9, 1.51633),
        (-26.282, 0.27, None),
        (-257.963, 2.35, 1.64),
        (-103.899, d24, None),  # 24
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
