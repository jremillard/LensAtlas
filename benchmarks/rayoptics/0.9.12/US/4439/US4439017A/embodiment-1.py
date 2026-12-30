"""Zoom lens, 15 elements, 81.4 to 194.2 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d15, d27
    1: (1.65, 29.52, 12.0, 40.39547),
    2: (22.38, 19.62, 1.17, 40.39048),
    3: (37.65, 2.23, 3.29, 40.40497),
}


def rows(d5, d12, d15, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (111.84, 2.8, 1.72825),  # 1
        (62.77, 7.21, 1.497),
        (-758.0, 0.16, None),
        (96.72, 5.3, 1.49831),
        (-877.93, d5, None),  # 5
        (-2966.17, 1.59, 1.713),
        (74.0, 2.12, None),
        (-398.95, 4.56, 1.80518),
        (-36.16, 1.59, 1.6968),
        (200.51, 2.55, None),  # 10
        (-54.81, 1.59, 1.6968),
        (348.75, d12, None),
        (168.68, 6.36, 1.618),
        (-33.68, 1.5, 1.7552),
        (-67.15, d15, None),  # 15
        (36.91, 3.61, 1.497),
        (109.76, 2.95, None),
        (46.8, 4.93, 1.56873),
        (120.01, 3.22, None),
        (-519.351, 1.5, 1.834),  # 20
        (145.18, 38.33, None),
        (86.55, 2.3, 1.60342),
        (-851.34, 3.57, None),
        (-23.19, 1.5, 1.7725),
        (-178.28, 0.15, None),  # 25
        (70.73, 4.5, 1.60562),
        (-95.86, d27, None),  # 27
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
out["f_g1"] = focal_length(build(table[15:27]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
