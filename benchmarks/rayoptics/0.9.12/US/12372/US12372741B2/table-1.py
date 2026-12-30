"""Telephoto lens, 19 elements, 292.5 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (125.14, 6.663, 1.53775),  # 1
    (1851.356, 0.15, None),
    (59.805, 10.676, 1.437001),
    (262.678, 28.838, None),
    (46.054, 7.325, 1.437001),  # 5
    (4710.018, 1.6, 1.90265),
    (30.903, 1.232, None),
    (31.124, 7.235, 1.437001),
    (211.923, 4.436, None),
    (64.379, 5.654, 1.66382),  # 10
    (-76.867, 1.3, 1.654115),
    (84.138, 4.271, None),
    (0.0, 4.0, None),
    (898.004, 1.1, 1.496997),
    (37.914, 20.506, None),  # 15
    (-122.862, 2.483, 1.48749),
    (-51.275, 1.5, None),
    (212.753, 3.3, 1.62004),
    (-38.078, 1.1, 1.59319),
    (42.404, 1.65, None),  # 20
    (-1123.057, 1.1, 1.59349),
    (48.084, 1.5, None),
    (36.98, 7.966, 1.61266),
    (-28.819, 1.3, 1.59319),
    (237.49, 2.0, None),  # 25
    (60.518, 1.3, 1.92286),
    (21.378, 7.261, 1.720467),
    (-1990.403, 5.379, None),
    (-44.86, 1.3, 1.816),
    (36.494, 4.671, 1.737999),  # 30
    (197.557, 0.5, None),
    (53.113, 5.7, 1.58144),
    (-118.041, 35.637356, None),  # 33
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
