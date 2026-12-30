"""Lithography lens with a concave mirror and an off-axis slit for 193 nm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.4  # nm
STOP = 50
EPD = 1.0  # no value depends on it
DISTANCE = 60.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (-210.0, 18.0, 1.56019),  # 1
    (-233.058, 1.734, None),
    (301.818, 32.109, 1.50138),
    (-415.393, 19.449, None),
    (154862.242, 15.248, 1.56019),  # 5
    (-528.109, 5.46, None),
    (-316.309, 18.0, 1.56019),
    (275.57, 74.064, None),
    (342.313, 48.0, 1.50138),
    (-248.024, 1.806, None),  # 10
    (-250.0, 20.0, 1.56019),
    (3438.11, 286.849, None),
    (390.013, 40.0, 1.50138),
    (-2017.162, 22.849, None),
    (421.041, 20.0, 1.56019),  # 15
    (230.317, 47.916, None),
    (-222.542, 20.0, 1.56019),
    (988.626, 7.27, None),
    (-11949.023, 27.617, 1.50138),
    (-328.913, 0.5, None),  # 20
    (365.306, 42.285, 1.56019),
    (-1713.365, 160.144, None),
    (-283.704, 30.0, 1.56019),
    (1076.349, 30.701, None),
    (-353.136, -30.701, "mirror"),  # 25
    (1076.349, -30.0, 1.56019),
    (-283.704, -160.144, None),
    (-1713.365, -42.285, 1.56019),
    (365.306, -0.5, None),
    (-328.913, -27.617, 1.50138),  # 30
    (-11949.023, -7.27, None),
    (988.626, -20.0, 1.56019),
    (-222.542, -47.916, None),
    (230.317, -20.0, 1.56019),
    (421.041, -22.849, None),  # 35
    (-2017.162, -40.0, 1.50138),
    (390.013, -286.849, None),
    (3438.11, -20.0, 1.56019),
    (-250.0, -1.806, None),
    (-248.024, -48.0, 1.50138),  # 40
    (342.313, -4.064, None),
    (0.0, 180.0, "mirror"),
    (506.214, 34.041, 1.50138),
    (-256.332, 3.017, None),
    (-250.0, 20.0, 1.56019),  # 45
    (-1453.242, 422.966, None),
    (0.0, -150.0, "mirror"),
    (-285.38, -30.0, 1.56019),
    (-954.824, -50.0, None),
    (0.0, -78.332, None),  # 50
    (-220.0, -45.0, 1.50138),
    (-2665.536, -6.535, None),
    (-200.0, -27.411, 1.56019),
    (-516.467, -18.844, None),
    (632.373, -30.0, 1.56019),  # 55
    (-1060.585, -19.112, None),
    (-553.788, -45.0, 1.56019),
    (5823.302, -0.5, None),
    (-153.299, -45.0, 1.56019),
    (-120.0, -1.243, None),  # 60
    (-125.615, -66.0, 1.56019),
    (3036.218, -17.0, None),  # 62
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


out = {}
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
