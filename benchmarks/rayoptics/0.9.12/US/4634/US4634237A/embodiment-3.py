"""Zoom lens, 20 elements, 9.26 to 134 mm, f/1.6 to 2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.46  # no value depends on it

POSITIONS = {  # d8, d16, d19, d35
    1: (0.11, 42.69, 7.21, 39.51835),
    2: (28.66, 10.53, 10.81, 39.51601),
    3: (41.94, 3.43, 4.62, 39.5377),
}


def rows(d8, d16, d19, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (-558.96, 5.6, 1.79208),  # 1
        (105.79, 5.5, None),
        (189.23, 9.4, 1.59522),
        (-144.3, 0.2, None),
        (75.76, 9.5, 1.59522),  # 5
        (-781.31, 0.2, None),
        (53.69, 6.9, 1.59523),
        (134.86, d8, None),
        (43.11, 1.0, 1.883),
        (17.27, 3.3, None),  # 10
        (85.13, 0.9, 1.84491),
        (18.28, 2.2, 1.81281),
        (42.2, 3.4, None),
        (-18.46, 0.9, 1.8449),
        (23.38, 3.8, 1.8705),  # 15
        (-56.26, d16, None),
        (-24.82, 0.9, 1.77659),
        (30.78, 3.6, 1.8705),
        (382.1, d19, None),
        (-91.8, 5.1, 1.48946),  # 20
        (-26.3, 0.2, None),
        (230.0, 5.5, 1.44821),
        (-42.18, 0.2, None),
        (43.5, 7.9, 1.50009),
        (-47.38, 0.3, None),  # 25
        (-43.37, 1.5, 1.84486),
        (-1059.34, 39.75, None),
        (103.0, 2.0, 1.88297),
        (42.84, 8.7, 1.46593),
        (-38.79, 0.2, None),  # 30
        (296.66, 2.0, 1.88298),
        (26.0, 7.0, 1.46593),
        (-101.8, 0.2, None),
        (27.45, 4.6, 1.51239),
        (311.0, d35, None),  # 35
    ]


def build(table, distance=1e10, front=1.0):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    sm.gaps[0].medium = ConstantIndex(front, "front")
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["f_g1"] = focal_length(build(table[0:8]))
out["f_g2"] = focal_length(build(table[8:16]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
