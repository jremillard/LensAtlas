"""Telephoto lens, 11 elements, 98.4309 to 100 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d11, d14, d19
    1: (14.2136, 3.3715, 17.8557, 33.66863),
    2: (15.7089, 4.1971, 14.7113, 34.49544),
    3: (20.3641, 4.1971, 9.2309, 35.32784),
}


def rows(d8, d11, d14, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (67.6668, 7.835, 1.60311),  # 1
        (-249.6781, 0.2019, None),
        (46.155, 6.3918, 1.497),
        (201.1326, 3.0928, None),
        (-397.5636, 3.0928, 1.64769),  # 5
        (42.9978, 2.8864, None),
        (66.2145, 4.9485, 1.497),
        (3864.6596, d8, None),
        (-109.1493, 3.5876, 1.70154),
        (-46.535, 2.8866, 1.49831),  # 10
        (111.3747, d11, None),
        (437.191, 3.5052, 1.58144),
        (-56.9916, 2.4742, 1.49831),
        (30.3915, d14, None),
        (98.7285, 3.0928, 1.7725),  # 15
        (-36.9204, 1.2368, None),
        (-34.1713, 1.2371, 1.60342),
        (27.4803, 3.0928, 1.734),
        (-239.0432, d19, None),  # 19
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
out["fg5"] = focal_length(build(table[8:11]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
