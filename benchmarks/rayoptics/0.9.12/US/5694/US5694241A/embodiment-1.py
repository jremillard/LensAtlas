"""Lithography lens with a beam splitter and a concave mirror for 193 nm, NA 0.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.4  # nm
STOP = 32
EPD = 1.0  # no value depends on it
DISTANCE = 79.857  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (-311.138, 27.0, 1.56019),  # 1
    (-271.921, 0.5, None),
    (237.26, 30.0, 1.50138),
    (610.698, 117.712, None),
    (0.0, 170.0, 1.56019),  # 5
    (0.0, 314.541, None),
    (-201.381, 20.0, 1.56019),
    (-994.854, 94.34, None),
    (-381.239, -94.34, "mirror"),
    (-994.854, -20.0, 1.56019),  # 10
    (-201.381, -314.541, None),
    (0.0, -170.0, 1.56019),
    (0.0, -2.218, None),
    (-1206.774, -35.0, 1.50138),
    (297.899, -5.0, None),  # 15
    (285.664, -20.0, 1.56019),
    (375.528, -44.302, None),
    (-378.397, -15.0, 1.56019),
    (-282.214, -134.601, None),
    (-516.078, -20.0, 1.56019),  # 20
    (-371.665, -5.0, None),
    (-585.552, -30.0, 1.50138),
    (627.032, -562.158, None),
    (-2779.3, -45.6, 1.50138),
    (298.39, -12.0, None),  # 25
    (263.463, -17.1, 1.56019),
    (369.388, -0.57, None),
    (-477.301, -45.6, 1.56019),
    (-3437.574, -20.0, None),
    (443.088, -29.667, 1.56019),  # 30
    (-8075.675, -276.226, None),
    (0.0, -47.749, None),
    (1076.2, -39.937, 1.56019),
    (458.143, -1.14, None),
    (-337.836, -39.9, 1.50138),  # 35
    (1801.6, -0.57, None),
    (-290.085, -40.0, 1.50138),
    (28919.47, -9.6, None),
    (801.91, -19.0, 1.56019),
    (-321.339, -0.57, None),  # 40
    (-156.673, -47.5, 1.50138),
    (2500.0, -1.14, None),
    (2000.0, -19.0, 1.56019),
    (-136.158, -11.0, None),
    (-198.569, -30.0, 1.56019),  # 45
    (-11265.58, -0.57, None),
    (-175.348, -57.0, 1.56019),
    (-113.028, -4.0, None),
    (-100.548, -68.4, 1.56019),
    (-5285.724, -15.333, None),  # 50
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
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
