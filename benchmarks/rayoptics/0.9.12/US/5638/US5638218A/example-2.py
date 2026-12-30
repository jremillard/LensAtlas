"""Lithography lens with a mirror for 193.3 nm, 1:4, NA 0.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it
DISTANCE = 30.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (536.013, 16.544, 1.56019),  # 1
    (-847.69, 167.282, None),
    (568.928, 15.0, 1.56019),
    (231.891, 0.1, None),
    (168.349, 16.292, 1.56019),  # 5
    (256.785, 178.436, None),
    (-120.385, 15.0, 1.56019),
    (-135.884, 18.008, None),
    (376.915, 15.0, 1.56019),
    (663.107, 63.216, None),  # 10
    (938.059, 15.0, 1.56019),
    (-6973.121, 0.1, None),
    (0.0, 150.0, 1.56019),
    (0.0, 11.882, None),
    (-325.736, -11.882, "mirror"),  # 15
    (0.0, -90.0, 1.56019),
    (0.0, 90.0, "mirror"),
    (0.0, 2.706, None),
    (-343.777, 9.5, 1.56019),
    (-628.758, 0.1, None),  # 20
    (85.411, 9.5, 1.56019),
    (143.568, 0.329, None),
    (84.172, 9.5, 1.56019),
    (172.975, 0.1, None),
    (106.271, 9.5, 1.56019),  # 25
    (54.694, 6.72, None),
    (76.677, 15.485, 1.56019),
    (1558.617, 5.0, None),  # 28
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
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
print(json.dumps(out))
