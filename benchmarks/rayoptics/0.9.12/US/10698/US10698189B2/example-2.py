"""Zoom lens, 13 elements, 71.4 to 294 mm, f/4.53 to 6.34. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d12, d23
    1: (3.0, 25.565, 13.818, 38.512303),
    2: (27.049, 21.031, 14.86, 38.710901),
    3: (51.658, 2.0, 15.725, 64.509352),
}


def rows(d5, d10, d12, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (86.514, 5.5, 1.5168),  # 1
        (-590.674, 0.642, None),
        (118.266, 1.5, 1.62004),
        (37.8433, 8.0, 1.5168),
        (464.323, d5, None),  # 5
        (-180.03, 1.0, 1.6968),
        (18.7396, 3.789, 1.80518),
        (47.3058, 2.843, None),
        (-40.0856, 1.0, 1.7725),
        (426.1263, d10, None),  # 10
        (80.5313, 3.897, 1.5168),
        (-54.0834, d12, None),
        (77.9117, 4.895, 1.48749),
        (-30.8533, 1.0, 1.72825),
        (-280.6767, 0.2, None),  # 15
        (35.5006, 3.29, 1.48749),
        (199.3937, 2.336, None),
        (0.0, 34.528, None),
        (115.8527, 1.0, 1.7725),
        (18.2444, 5.0, 1.6727),  # 20
        (-110.1987, 4.0, None),
        (-24.6132, 1.0, 1.8061),
        (-57.1535, d23, None),  # 23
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
