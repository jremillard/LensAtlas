"""Lithography lens for 193 nm, NA 0.6, 1/4, of quartz and fluorite, embodiment 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.4  # nm
STOP = 37
EPD = 1.0  # no value depends on it
DISTANCE = 103.390978  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (-453.18731, 17.0, 1.56019),  # 1
    (370.52697, 13.613089, None),
    (710.84358, 26.0, 1.56019),
    (-350.782, 1.0, None),
    (367.53957, 28.0, 1.56019),  # 5
    (-567.4754, 1.0, None),
    (289.50734, 29.0, 1.56019),
    (-899.09021, 1.0, None),
    (199.45895, 23.0, 1.56019),
    (103.612, 15.764153, None),  # 10
    (188.56105, 25.8, 1.56019),
    (-574.20881, 4.242446, None),
    (3000.0, 16.61684, 1.56019),
    (118.18165, 21.762847, None),
    (-336.11504, 15.0, 1.56019),  # 15
    (161.39927, 25.871656, None),
    (-120.57109, 15.0, 1.56019),
    (0.0, 33.99581, None),
    (-2985.44349, 36.97923, 1.56019),
    (-150.1055, 11.68359, None),  # 20
    (-122.25791, 28.0, 1.56019),
    (-204.992, 1.0, None),
    (0.0, 29.24, 1.56019),
    (-312.57215, 1.0, None),
    (965.45342, 27.0, 1.56019),  # 25
    (-643.40298, 1.0, None),
    (258.6745, 39.0, 1.50138),
    (-2967.14698, 1.0, None),
    (246.35328, 35.6, 1.50138),
    (-2970.04481, 1.0, None),  # 30
    (0.0, 24.0, 1.56019),
    (157.63171, 10.667015, None),
    (234.15227, 17.0, 1.56019),
    (157.6618, 32.592494, None),
    (-200.72428, 15.0, 1.56019),  # 35
    (432.89447, 37.939196, None),
    (0.0, 24.4, None),
    (-175.71116, 17.0, 1.56019),
    (-2985.98357, 1.0, None),
    (-2985.997, 35.5, 1.50138),  # 40
    (-189.63629, 1.0, None),
    (-3000.0, 24.4, 1.56019),
    (-350.29744, 1.0, None),
    (362.38815, 46.5, 1.50138),
    (-361.31567, 10.87, None),  # 45
    (-251.97148, 23.0, 1.56019),
    (-662.28158, 1.0, None),
    (238.987, 38.1, 1.50138),
    (1994.63265, 1.0, None),
    (211.51173, 33.4, 1.50138),  # 50
    (720.0, 1.0, None),
    (129.92966, 46.0, 1.50138),
    (669.85166, 2.783304, None),
    (970.74182, 19.986222, 1.56019),
    (78.2021, 6.273142, None),  # 55
    (86.12755, 32.522737, 1.56019),
    (230.0, 2.86248, None),
    (232.22064, 44.183443, 1.56019),
    (350.03691, 19.466219, None),  # 59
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
