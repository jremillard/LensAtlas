"""Catadioptric lithography lens for 193 nm, 4 times smaller, NA 0.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.0  # nm
STOP = 44
EPD = 1.0  # no value depends on it
DISTANCE = 70.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (290.273, 35.0, 1.50138),  # 1
    (-674.162, 39.352, None),
    (-506.467, 20.0, 1.56019),
    (498.954, 119.438, None),
    (271.026, 30.0, 1.56019),  # 5
    (229.361, 50.0, None),
    (-180.066, 27.02, 1.56019),
    (-202.182, 39.804, None),
    (19092.913, 32.234, 1.56019),
    (-896.703, 24.223, None),  # 10
    (430.839, 46.073, 1.50138),
    (-2665.159, 8.252, None),
    (616.588, 40.0, 1.56019),
    (280.652, 632.215, None),
    (-304.614, 20.0, 1.56019),  # 15
    (-1074.964, 20.0, None),
    (-471.586, -20.0, "mirror"),
    (-1074.964, -20.0, 1.56019),
    (-304.614, -632.215, None),
    (280.652, -40.0, 1.56019),  # 20
    (616.588, -8.252, None),
    (-2665.159, -46.073, 1.50138),
    (430.839, -24.223, None),
    (-896.703, -32.234, 1.56019),
    (19092.913, -39.804, None),  # 25
    (-202.182, -27.02, 1.56019),
    (-180.066, -50.0, None),
    (229.361, -30.0, 1.56019),
    (271.026, -119.438, None),
    (5741.394, -20.0, 1.56019),  # 30
    (-313.761, -0.1, None),
    (-263.813, -55.0, 1.50138),
    (199.509, -5.0, None),
    (198.081, -20.0, 1.56019),
    (-298.298, -5.0, None),  # 35
    (-359.536, -50.0, 1.50138),
    (518.415, -0.09, None),
    (-334.348, -40.0, 1.56019),
    (-357.165, -204.354, None),
    (-37330.828, -50.416, 1.56019),  # 40
    (854.546, -0.09, None),
    (-1110.031, -50.0, 1.56019),
    (2829.652, -675.723, None),
    (0.0, -100.51, None),
    (-540.067, -50.0, 1.56019),  # 45
    (7370.455, -1.0, None),
    (-235.15, -50.0, 1.56019),
    (-1899.379, -1.0, None),
    (-502.12, -40.0, 1.56019),
    (-564.992, -1.0, None),  # 50
    (-207.43, -60.0, 1.50138),
    (-734.637, -10.0, None),
    (2305.405, -30.0, 1.56019),
    (1231.005, -5.0, None),
    (972.253, -20.0, 1.56019),  # 55
    (-343.658, -0.1, None),
    (-175.595, -40.0, 1.56019),
    (-80.95, -7.0, None),
    (-77.66, -50.0, 1.50138),
    (1440.669, -15.0, None),  # 60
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
