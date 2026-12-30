"""Lithography lens with a beam splitter and a concave mirror for 193 nm, NA 0.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.4  # nm
STOP = 28
EPD = 1.0  # no value depends on it
DISTANCE = 90.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (-411.733, 27.0, 1.56019),  # 1
    (656.617, 31.742, None),
    (-3741.142, 32.0, 1.56019),
    (-354.176, 0.503, None),
    (-764.495, 25.0, 1.50138),  # 5
    (-984.019, 16.283, None),
    (944.33, 35.0, 1.56019),
    (-311.518, 130.0, None),
    (0.0, -70.051, "mirror"),
    (-220.08, -30.0, 1.56019),  # 10
    (-12028.477, -6.273, None),
    (-792.911, -25.0, 1.50138),
    (-182.584, -21.779, None),
    (637.333, -15.0, 1.56019),
    (-192.509, -30.0, None),  # 15
    (0.0, -85.0, 1.56019),
    (0.0, 85.0, "mirror"),
    (0.0, 2.0, None),
    (0.0, 12.0, 1.50138),
    (0.0, 10.0, None),  # 20
    (-667.9, -10.0, "mirror"),
    (0.0, -12.0, 1.56019),
    (0.0, -2.0, None),
    (0.0, -170.0, 1.56019),
    (0.0, -2.0, None),  # 25
    (0.0, -12.0, 1.56019),
    (0.0, -20.0, None),
    (0.0, -30.0, None),
    (212.978, -15.0, 1.56019),
    (1823.089, -0.5, None),  # 30
    (1971.531, -31.131, 1.50138),
    (154.948, -0.651, None),
    (154.191, -15.0, 1.56019),
    (-570.342, -1.857, None),
    (-683.896, -35.283, 1.50138),  # 35
    (240.387, -0.5, None),
    (-3549.019, -23.137, 1.50138),
    (372.821, -0.5, None),
    (-250.881, -28.475, 1.50138),
    (-5813.5, -0.5, None),  # 40
    (-143.799, -42.816, 1.50138),
    (-18731.56, -1.471, None),
    (5653.732, -15.0, 1.56019),
    (-212.945, -0.5, None),
    (-120.884, -37.292, 1.50138),  # 45
    (-353.658, -0.5, None),
    (-266.801, -15.14, 1.56019),
    (-72.574, -5.818, None),
    (-90.591, -34.587, 1.50138),
    (-278.105, -0.5, None),  # 50
    (-186.822, -36.761, 1.56019),
    (-635.651, -15.0, None),  # 52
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
