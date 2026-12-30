"""Telephoto lens, 19 elements, 390 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (187.004, 7.233, 1.53775),  # 1
    (1083.302, 0.2, None),
    (90.597, 12.867, 1.433837),
    (430.769, 53.926, None),
    (60.452, 9.061, 1.437001),  # 5
    (-2517.992, 2.2, 1.90265),
    (43.878, 1.547, None),
    (43.725, 8.825, 1.437001),
    (492.119, 11.552, None),
    (89.096, 6.561, 1.66382),  # 10
    (-94.634, 1.6, 1.654115),
    (141.27, 6.541, None),
    (0.0, 6.48, None),
    (-2070.936, 1.2, 1.496997),
    (46.571, 24.107, None),  # 15
    (-370.106, 2.907, 1.48749),
    (-72.395, 1.5, None),
    (178.417, 3.0, 1.737999),
    (-91.168, 1.1, 1.59319),
    (49.487, 2.2, None),  # 20
    (-130.831, 1.1, 1.59349),
    (65.238, 2.0, None),
    (47.376, 9.008, 1.57957),
    (-30.682, 1.4, 1.59319),
    (-219.958, 2.409, None),  # 25
    (72.361, 1.4, 1.92286),
    (26.665, 6.906, 1.720467),
    (352.438, 3.947, None),
    (-84.126, 1.4, 1.816),
    (35.011, 5.0, 1.737999),  # 30
    (83.719, 2.0, None),
    (67.601, 5.368, 1.801),
    (-179.297, 60.889766, None),  # 33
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
