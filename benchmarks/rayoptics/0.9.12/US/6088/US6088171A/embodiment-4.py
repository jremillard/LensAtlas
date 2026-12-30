"""Lithography lens for 193 nm, NA 0.6, 1/4, of quartz and fluorite, embodiment 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.4  # nm
STOP = 41
EPD = 1.0  # no value depends on it
DISTANCE = 64.520598  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (-235.90617, 53.78469, 1.56019),  # 1
    (-270.16209, 0.5, None),
    (1127.6881, 23.0, 1.56019),
    (-458.14547, 0.36773, None),
    (309.41543, 24.90154, 1.56019),  # 5
    (-1621.84734, 0.5, None),
    (214.91745, 45.302946, 1.56019),
    (125.60336, 11.179, None),
    (197.70102, 22.4199, 1.56019),
    (-673.74044, 0.0, None),  # 10
    (452.71985, 17.0, 1.56019),
    (114.80732, 19.5, None),
    (-353.2711, 16.0, 1.56019),
    (174.94617, 23.52055, None),
    (-160.93746, 16.28083, 1.56019),  # 15
    (1343.01697, 25.994827, None),
    (-246.69033, 22.509494, 1.56019),
    (-154.78807, 11.564785, None),
    (-127.42035, 45.572168, 1.56019),
    (-182.19878, 0.5, None),  # 20
    (-1134.00789, 26.0, 1.50138),
    (-248.33375, 0.5, None),
    (782.76783, 27.0, 1.50138),
    (-438.84333, 0.5, None),
    (267.38925, 27.5, 1.50138),  # 25
    (-5093.23484, 0.5, None),
    (244.65801, 32.0, 1.50138),
    (1588.2139, 0.5, None),
    (1628.15704, 21.963457, 1.56019),
    (266.08836, 2.0, None),  # 30
    (279.13822, 26.25101, 1.50138),
    (1381.05415, 0.5, None),
    (1027.40289, 16.0, 1.56019),
    (133.99485, 30.0, None),
    (-228.39309, 13.0, 1.56019),  # 35
    (169.83955, 0.5, None),
    (159.15726, 35.0, 1.50138),
    (-143.16, 0.5, None),
    (-144.77183, 13.0, 1.56019),
    (409.94567, 35.8, None),  # 40
    (0.0, 23.59353, None),
    (-135.57463, 14.318428, 1.56019),
    (-16818.16789, 0.36773, None),
    (60950.20145, 31.0, 1.50138),
    (-159.57823, 0.36773, None),  # 45
    (-1506.50081, 20.15161, 1.50138),
    (-398.40906, 0.36773, None),
    (761.40374, 39.0, 1.50138),
    (-208.3477, 4.5, None),
    (-192.3344, 20.0, 1.56019),  # 50
    (-407.53523, 0.0, None),
    (431.18425, 43.0, 1.50138),
    (-390.96789, 1.0, None),
    (-383.12423, 21.0, 1.56019),
    (331.78052, 0.5, None),  # 55
    (303.35407, 34.0, 1.50138),
    (-1111.68345, 0.36773, None),
    (282.13377, 28.5, 1.50138),
    (2418.86602, 0.36773, None),
    (210.27525, 28.0, 1.50138),  # 60
    (623.76444, 0.36773, None),
    (143.38374, 38.68521, 1.50138),
    (3343.33158, 1.10319, None),
    (31337.12818, 20.0, 1.56019),
    (96.43594, 4.5, None),  # 65
    (107.06192, 28.0, 1.50138),
    (-856.93233, 0.5, None),
    (-896.03322, 18.0, 1.56019),
    (79.31691, 1.5, None),
    (81.33364, 21.0, 1.50138),  # 70
    (-375.43232, 0.5, None),
    (-385.0, 34.811128, 1.56019),
    (646.31465, 15.33, None),  # 73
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
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["image"] = focus(lens)
out["f"] = None  # this program cannot calculate it
print(json.dumps(out))
