"""Telephoto lens, 19 elements, 390 mm, f/4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (221.433, 5.87, 1.53775),  # 1
    (4228.581, 0.3, None),
    (81.234, 11.748, 1.437001),
    (472.777, 48.082, None),
    (53.231, 8.876, 1.437001),  # 5
    (-626.318, 2.0, 1.90043),
    (42.149, 1.5, None),
    (41.831, 7.935, 1.437001),
    (1105.379, 11.821, None),
    (109.247, 5.876, 1.66382),  # 10
    (-70.652, 1.5, 1.672999),
    (195.927, 7.351, None),
    (0.0, 5.381, None),
    (-1280.351, 1.2, 1.496997),
    (43.128, 20.568, None),  # 15
    (-115.551, 2.531, 1.48749),
    (-51.834, 2.0, None),
    (184.433, 3.0, 1.64769),
    (-50.33, 1.1, 1.59319),
    (44.097, 2.0, None),  # 20
    (-159.759, 1.1, 1.59349),
    (56.912, 2.0, None),
    (35.605, 6.762, 1.737999),
    (-45.88, 1.4, 1.76385),
    (-190.397, 2.0, None),  # 25
    (-742.135, 1.4, 1.92286),
    (23.106, 7.608, 1.62004),
    (-75.897, 3.414, None),
    (-37.788, 1.4, 1.76385),
    (38.546, 6.695, 1.737999),  # 30
    (-86.21, 0.2, None),
    (52.571, 3.6, 1.58144),
    (147.363, 55.198884, None),  # 33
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
