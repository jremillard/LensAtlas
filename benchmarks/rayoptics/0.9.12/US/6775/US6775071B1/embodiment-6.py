"""Film scanning zoom lens at constant object to image distance, 0.3x to 0.5x, embodiment 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 22
EPD = 1.0  # no value depends on it
DISTANCE = 50.0  # of the object

POSITIONS = {  # d1, d7, d15, d21, d33, d37
    1: (68.668, 65.281, 3.0, 2.77, 20.686, 0.002812795),
    2: (51.352, 56.35, 32.024, 2.825, 17.854, 0.003852043),
    3: (36.703, 50.311, 53.396, 3.398, 16.597, 0.004228025),
}


def rows(d1, d7, d15, d21, d33, d37):
    """Surfaces 1 to 37: radius (0 is flat), thickness, index."""
    return [
        (0.0, d1, None),  # 1
        (361.325, 12.0, 1.48915),
        (-65.319, 0.3, None),
        (-90.3503, 8.0, 1.61639),
        (45.5593, 11.355, None),  # 5
        (65.7955, 12.0, 1.43985),
        (-101.4028, d7, None),
        (113.0032, 7.0, 1.61639),
        (53.1618, 7.854, None),
        (84.6315, 8.348, 1.43985),  # 10
        (-82.9242, 2.346, None),
        (-51.6817, 6.901, 1.61639),
        (-78.9538, 0.3, None),
        (-746.1406, 7.363, 1.43985),
        (-54.9986, d15, None),  # 15
        (40.2152, 4.672, 1.69417),
        (202.9669, 0.3, None),
        (25.2156, 9.337, 1.72538),
        (20.5989, 1.486, None),
        (47.229, 2.0, 1.72538),  # 20
        (17.1952, d21, None),
        (0.0, 8.09, None),
        (-31.8155, 12.0, 1.61669),
        (23.4115, 6.316, 1.48915),
        (-23.1015, 1.525, None),  # 25
        (-17.3296, 0.137, 1.61639),
        (121.5936, 4.365, None),
        (236.9154, 8.477, 1.43985),
        (-20.8758, 0.3, None),
        (78.3373, 5.274, 1.43985),  # 30
        (-103.6059, 0.983, None),
        (81.5041, 5.879, 1.43985),
        (-103.9512, d33, None),
        (0.0, 33.0, 1.61173),
        (0.0, 13.2, 1.51825),  # 35
        (0.0, 0.5, None),
        (0.0, d37, None),  # 37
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
table = rows(*POSITIONS[1])
lens = build(table, distance=DISTANCE)
out["m_1"] = magnification(lens)
out["image"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["m_2"] = magnification(lens)
table = rows(*POSITIONS[3])
lens = build(table, distance=DISTANCE)
out["m_3"] = magnification(lens)
print(json.dumps(out))
