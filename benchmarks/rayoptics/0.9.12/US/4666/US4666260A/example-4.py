"""Telephoto lens, 10 elements, 200 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d13, d17, d19
    1: (1e10, 7.31, 49.94, 61.031148),
    2: (301.8, 60.91, 46.34, 61.248474),
}


def rows(d13, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (100.422, 5.7, 1.48749),  # 1
        (1429.49, 0.5, None),
        (56.341, 9.02, 1.497),
        (854.349, 0.5, None),
        (51.589, 6.56, 1.497),  # 5
        (109.922, 3.07, None),
        (283.128, 7.0, 1.6134),
        (32.879, 10.0, None),
        (-117.511, 2.5, 1.63636),
        (136.356, 7.63, 1.6968),  # 10
        (-202.731, 0.2, None),
        (99.389, 3.57, 1.7725),
        (756.104, d13, None),
        (-230.002, 2.66, 1.80518),
        (-70.366, 0.1, None),  # 15
        (-81.76, 4.59, 1.7725),
        (51.723, d17, None),
        (78.773, 5.0, 1.51633),
        (-330.88, d19, None),  # 19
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
