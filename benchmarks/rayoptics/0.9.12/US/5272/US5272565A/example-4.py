"""Zoom lens, 12 elements, 36 to 131 mm, f/4.6 to 5.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d21, d27
    1: (2.7, 20.391, 4.135),
    2: (20.015, 8.9, 24.866),
    3: (32.197, 0.682, 60.525),
}


def rows(d6, d21, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (-114.2091, 2.0, 1.85026),  # 1
        (63.9089, 0.8, None),
        (84.6378, 5.0, 1.60311),
        (-100.8314, 0.1, None),
        (48.3639, 5.0, 1.589),  # 5
        (-148.298, d6, None),
        (-81.8877, 1.2, 1.7725),
        (22.9828, 1.6657, None),
        (32.4022, 3.6565, 1.84666),
        (-289.3354, 1.0, None),  # 10
        (0.0, 22.0, 1.51633),
        (0.0, 1.0, None),
        (0.0, 1.0, None),
        (131.6856, 4.0, 1.58913),
        (-25.7432, 1.0, None),  # 15
        (-20.3621, 1.2, 1.84666),
        (805.0231, 0.8833, None),
        (-194.007, 3.4653, 1.66672),
        (-26.3769, 0.1, None),
        (110.5014, 3.6512, 1.60729),  # 20
        (-36.8936, d21, None),
        (-157.6511, 3.6687, 1.78472),
        (-34.502, 0.1, None),
        (-80.3909, 1.8395, 1.734),
        (100.9734, 7.0, None),  # 25
        (-19.3945, 2.0501, 1.7725),
        (-176.3621, d27, None),  # 27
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
out["f_g1"] = focal_length(build(table[0:6]))
out["f_g2"] = focal_length(build(table[6:21]))
out["f_g3"] = focal_length(build(table[21:27]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
