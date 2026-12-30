"""Camera lens, 10 elements, 39.14 mm, f/3.76. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d10, d16
    1: (1e10, 12.0835, 3.7111),
    2: (75.086, 12.3858, 18.5251),
    3: (34.477, 13.6139, 33.035),
}


def rows(d10, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (54.2302, 2.0, 1.48749),  # 1
        (17.3305, 2.64, None),
        (49.6086, 1.0, 1.48749),
        (14.4559, 2.12, None),
        (31.2482, 3.0, 1.762),  # 5
        (-79.9498, 6.16, None),
        (27.4214, 4.0, 1.61272),
        (-23.9284, 0.1, None),
        (-65.2739, 2.0, 1.61293),
        (14.0969, d10, None),  # 10
        (0.0, 4.0, None),
        (-48.3211, 1.2, 1.62588),
        (39.1123, 4.0, 1.618),
        (-19.8696, 0.1, None),
        (71.4649, 3.45, 1.61881),  # 15
        (-484.0506, d16, None),
        (-212.3723, 1.2, 1.54814),
        (38.9548, 1.55, None),
        (-304.0438, 2.55, 1.744),
        (-46.298, 41.082648, None),  # 20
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
