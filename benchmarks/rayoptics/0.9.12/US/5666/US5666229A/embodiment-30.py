"""Zoom lens, 13 elements, 38.799 to 146.853 mm, f/3.9 to 9.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d14, d18, d23
    1: (2.2273, 9.7152, 3.7674, 7.6555, 14.7962),
    2: (7.61, 4.4285, 7.3613, 4.0613, 33.81978),
    3: (14.7855, 1.2558, 10.3543, 1.0687, 66.78046),
}


def rows(d3, d9, d14, d18, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (120.2315, 1.38, 1.86074),  # 1
        (43.7628, 4.4, 1.5186),
        (-53.8968, d3, None),
        (-40.1762, 1.26, 1.74809),
        (20.8189, 0.88, None),  # 5
        (21.3856, 2.76, 1.80458),
        (1851.4159, 1.6, None),
        (-21.7157, 1.26, 1.79668),
        (-52.5487, d9, None),
        (27.3726, 1.88, 1.62041),  # 10
        (-52.4243, 0.13, None),
        (30.8175, 2.51, 1.56384),
        (-30.7809, 1.26, 1.79631),
        (125.5814, d14, None),
        (0.0, 1.88, None),  # 15
        (38.5145, 2.51, 1.51835),
        (-15.3596, 1.26, 1.80518),
        (-40.1933, d18, None),
        (109.9525, 2.89, 1.78472),
        (-24.7439, 1.26, 1.79668),  # 20
        (617.7218, 4.63, None),
        (-12.9093, 1.51, 1.79668),
        (-57.6176, d23, None),  # 23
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
