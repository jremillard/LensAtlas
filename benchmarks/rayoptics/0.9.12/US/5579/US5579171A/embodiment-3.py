"""Zoom lens, 16 elements, 80.94 to 196 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 24
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d18, d28
    1: (2.6197, 26.3473, 17.40616, 65.984391),
    2: (42.4205, 1.9032, 2.04936, 65.984457),
}


def rows(d5, d13, d18, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (106.7776, 3.0, 1.80518),  # 1
        (74.319, 10.3, 1.49782),
        (-2628.0539, 0.2, None),
        (103.0273, 7.2, 1.49782),
        (2353.7795, d5, None),  # 5
        (-661.734, 3.9, 1.62588),
        (-73.993, 1.6, 1.56384),
        (48.2142, 7.1, None),
        (-65.9114, 1.5, 1.5168),
        (52.925, 4.7, 1.80458),  # 10
        (500.0781, 2.5, None),
        (-92.9982, 1.6, 1.713),
        (213.3106, d13, None),
        (862.0732, 4.5, 1.51835),
        (-67.7278, 0.2, None),  # 15
        (104.0599, 7.5, 1.56384),
        (-52.847, 1.7, 1.75692),
        (-545.6405, d18, None),
        (50.1843, 5.8, 1.49782),
        (848.3647, 0.2, None),  # 20
        (43.1565, 6.4, 1.48749),
        (2497.5, 1.8, 1.80458),
        (266.663, 9.4, None),
        (0.0, 2.0, None),
        (499.7065, 1.5, 1.744),  # 25
        (28.6057, 16.7, None),
        (86.0991, 3.3, 1.66755),
        (-193.7907, d28, None),  # 28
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
print(json.dumps(out))
