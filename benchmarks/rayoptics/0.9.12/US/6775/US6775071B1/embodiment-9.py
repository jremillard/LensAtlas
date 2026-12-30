"""Film scanning zoom lens at constant object to image distance, 0.3x to 0.5x, embodiment 9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 25
EPD = 1.0  # no value depends on it
DISTANCE = 21.0  # of the object

POSITIONS = {  # d2, d8, d18, d25, d37, d41
    1: (131.948, 3.0, 3.338, 6.47, 16.892, 0.001213895),
    2: (109.433, 7.576, 20.375, 11.057, 13.207, 0.001550452),
    3: (66.283, 32.565, 31.678, 13.774, 17.349, 0.001134617),
}


def rows(d2, d8, d18, d25, d37, d41):
    """Surfaces 1 to 41: radius (0 is flat), thickness, index."""
    return [
        (0.0, 26.161, None),  # 1
        (0.0, d2, None),
        (-153.301, 12.0, 1.48915),
        (-56.0044, 6.782, None),
        (-42.5771, 8.0, 1.61639),  # 5
        (-173.4981, 15.255, None),
        (-454.5776, 12.0, 1.43985),
        (-54.245, d8, None),
        (74.1238, 7.0, 1.61639),
        (47.962, 0.782, None),  # 10
        (50.6461, 6.639, 1.43985),
        (-395.4325, 2.526, None),
        (-67.473, 6.0, 1.61639),
        (-489.0704, 0.3, None),
        (162.7339, 5.252, 1.43985),  # 15
        (-122.6735, 0.3, None),
        (377.7299, 4.142, 1.43985),
        (-202.1041, d18, None),
        (108.3047, 4.106, 1.67765),
        (-192.0405, 0.454, None),  # 20
        (25.9085, 9.623, 1.83945),
        (24.8614, 2.939, None),
        (50.8391, 2.0, 1.83945),
        (18.5107, 3.223, None),
        (0.0, d25, None),  # 25
        (-23.8975, 8.198, 1.61639),
        (-142.2318, 1.569, None),
        (-27.6769, 12.0, 1.43985),
        (-15.4629, 0.617, None),
        (-15.4255, 2.0, 1.61639),  # 30
        (-32.9175, 0.3, None),
        (-193.4359, 5.561, 1.43985),
        (-30.6965, 0.3, None),
        (190.3831, 4.818, 1.43985),
        (-61.6979, 0.3, None),  # 35
        (63.1906, 4.652, 1.43985),
        (-264.7349, d37, None),
        (0.0, 33.0, 1.61173),
        (0.0, 13.2, 1.51825),
        (0.0, 0.5, None),  # 40
        (0.0, d41, None),  # 41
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
