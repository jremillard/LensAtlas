"""Lithography lens for 248 nm, NA 0.61. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.4  # nm
STOP = 28  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 121.885  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (-478.111, 27.441, 1.5084),  # 1
    (-191.4998, 2.232, None),
    (212.2182, 32.015, 1.5084),
    (-382.9994, 11.344, None),
    (406.196, 22.868, 1.5084),  # 5
    (129.7545, 23.269, None),
    (-235.6398, 7.011, 1.5084),
    (197.8461, 41.41, None),
    (-81.2372, 11.942, 1.5084),
    (615.9498, 13.302, None),  # 10
    (9231.9646, 35.235, 1.5084),
    (-165.4815, 0.921, None),
    (777.2557, 41.162, 1.5084),
    (-227.4999, 0.915, None),
    (699.0862, 27.441, 1.5084),  # 15
    (-520.648, 0.915, None),
    (505.6712, 27.441, 1.5084),
    (-1297.3977, 0.915, None),
    (208.7835, 27.891, 1.5084),
    (870.4941, 58.687, None),  # 20
    (-3688.2261, 8.69, 1.5084),
    (108.6197, 39.842, None),
    (-196.0262, 11.434, 1.5084),
    (340.9139, 52.565, None),
    (-76.8355, 11.754, 1.5084),  # 25
    (4588.2284, 12.013, None),
    (-293.0536, 22.868, 1.5084),
    (-145.6555, 1.371, None),
    (-3193.57, 41.162, 1.5084),
    (-152.0488, 0.915, None),  # 30
    (713.1951, 32.929, 1.5084),
    (-351.8, 0.915, None),
    (266.2131, 32.762, 1.5084),
    (2271.3875, 0.915, None),
    (170.4888, 28.969, 1.5084),  # 35
    (359.6486, 0.916, None),
    (111.2772, 76.146, 1.5084),
    (78.0854, 56.666, None),
    (48.5057, 16.986, 1.5084),
    (100.4989, 13.9424, None),  # 40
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = abs(magnification(lens))
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
