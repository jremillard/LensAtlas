"""Catadioptric lithography lens for 193 nm, 4 times smaller, NA 0.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.0  # nm
STOP = 42
EPD = 1.0  # no value depends on it
DISTANCE = 70.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (287.144, 40.0, 1.50138),  # 1
    (-654.578, 37.388, None),
    (-468.588, 0.0, 1.56019),
    (0.0, 0.0, 1.56019),
    (0.0, 30.0, 1.56019),  # 5
    (287.602, 142.483, None),
    (857.263, 40.0, 1.50138),
    (-432.301, 180.698, None),
    (435.998, 15.054, 1.56019),
    (189.589, 0.582, None),  # 10
    (190.208, 44.37, 1.50138),
    (332.634, 473.491, None),
    (-260.582, 18.637, 1.56019),
    (-871.619, 12.373, None),
    (-403.741, -12.373, "mirror"),  # 15
    (-871.619, -18.637, 1.56019),
    (-260.582, -473.491, None),
    (332.634, -44.37, 1.50138),
    (190.208, -0.582, None),
    (189.589, -15.054, 1.56019),  # 20
    (435.998, -180.698, None),
    (-432.301, -40.0, 1.50138),
    (857.263, -212.483, None),
    (-629.618, -31.363, 1.56019),
    (-233.002, -2.276, None),  # 25
    (-287.383, -42.592, 1.50138),
    (463.496, -4.51, None),
    (270.938, -19.747, 1.56019),
    (-412.821, -0.1, None),
    (-330.735, -40.0, 1.50138),  # 30
    (472.146, -318.76, None),
    (-2677.458, -31.408, 1.56019),
    (-688.5, -25.291, None),
    (-4988.43, -50.51, 1.56019),
    (1637.698, -28.9, None),  # 35
    (-1228.746, -31.614, 1.56019),
    (7885.189, -90.532, None),
    (-758.557, -35.419, 1.56019),
    (-7544.784, -165.679, None),
    (-529.077, -46.464, 1.56019),  # 40
    (-1873.024, -72.938, None),
    (0.0, -94.928, None),
    (-244.291, -52.0, 1.56019),
    (-1787.759, -30.111, None),
    (550.963, -27.0, 1.56019),  # 45
    (1507.41, -1.0, None),
    (-333.138, -37.0, 1.56019),
    (-14215.066, -1.0, None),
    (-159.422, -69.511, 1.56019),
    (-111.897, -6.929, None),  # 50
    (-124.699, -40.0, 1.50138),
    (-526.178, -6.431, None),
    (1849.537, -18.0, 1.56019),
    (-1103.833, -0.1, None),
    (-243.096, -30.0, 1.56019),  # 55
    (0.0, -15.0, None),  # 56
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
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
out["bf"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
