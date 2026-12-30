"""Lithography lens for 248 nm, NA 0.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.4  # nm
STOP = 36
EPD = 1.0  # no value depends on it
DISTANCE = 95.002  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (644.7879, 10.0, 1.50839),  # 1
    (332.4125, 5.236, None),
    (489.4379, 22.153, 1.50839),
    (-343.9589, 1.0, None),
    (300.6049, 21.654, 1.50839),  # 5
    (-754.9399, 1.0, None),
    (210.3952, 21.411, 1.50839),
    (-10084.177, 1.0, None),
    (168.8944, 12.667, 1.50839),
    (91.8488, 25.761, None),  # 10
    (2506.147, 11.953, 1.50839),
    (113.1104, 26.722, None),
    (-205.9002, 10.0, 1.50839),
    (203.1437, 25.66, None),
    (-107.1775, 12.552, 1.50839),  # 15
    (-1383.124, 13.743, None),
    (-199.1651, 18.849, 1.50839),
    (-146.9585, 1.0, None),
    (1633.508, 36.177, 1.50839),
    (-193.2242, 1.0, None),  # 20
    (413.9511, 37.469, 1.50839),
    (-357.2763, 1.0, None),
    (354.2471, 30.129, 1.50839),
    (-861.1354, 1.0, None),
    (212.5816, 26.345, 1.50839),  # 25
    (356.7634, 2.859, None),
    (143.8041, 17.274, 1.50839),
    (124.1645, 13.618, None),
    (180.7435, 16.532, 1.50839),
    (112.4036, 32.761, None),  # 30
    (-167.6385, 10.0, 1.50839),
    (213.1012, 28.093, None),
    (-117.6042, 14.657, 1.50839),
    (5213.975, 17.248, None),
    (-276.3001, 16.851, 1.50839),  # 35
    (-195.8018, 23.163, None),
    (-922.636, 28.973, 1.50839),
    (-185.4831, 1.0, None),
    (494.8513, 30.0, 1.50839),
    (-807.7331, 1.0, None),  # 40
    (332.863, 35.786, 1.50839),
    (-479.989, 12.295, None),
    (-258.4556, 18.0, 1.50839),
    (-912.7617, 1.0, None),
    (317.7747, 35.863, 1.50839),  # 45
    (-508.2967, 1.0, None),
    (138.8578, 27.975, 1.50839),
    (275.8559, 1.0, None),
    (130.7218, 39.838, 1.50839),
    (256.2264, 9.31, None),  # 50
    (1265.876, 36.609, 1.50839),
    (50.0034, 13.611, None),
    (50.0565, 22.273, 1.50839),
    (1595.011, 20.93, None),  # 54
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
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
