"""Telephoto lens, 9 elements, 194.9 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d10, d13
    1: (1e10, 4.87, 27.9),
    2: (1223.5, 17.88, 14.89),
}


def rows(d10, d13):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (112.693, 8.29, 1.48749),  # 1
        (0.0, 0.2, None),
        (51.4, 11.49, 1.497),
        (168.593, 0.3, None),
        (43.195, 9.43, 1.497),  # 5
        (97.81, 1.11, None),
        (137.977, 2.5, 1.60342),
        (30.398, 22.44, None),
        (83.33, 3.69, 1.48749),
        (176.08, d10, None),  # 10
        (3421.511, 4.96, 1.7495),
        (-42.11, 2.0, 1.7),
        (42.11, d13, None),
        (-47.092, 2.0, 1.7725),
        (-60.35, 3.27, None),  # 15
        (89.0, 4.45, 1.51112),
        (-89.0, 67.555942, None),  # 17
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
print(json.dumps(out))
