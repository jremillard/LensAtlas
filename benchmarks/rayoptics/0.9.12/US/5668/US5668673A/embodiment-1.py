"""Catadioptric lithography lens, 4 times smaller, NA 0.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 47.063  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (677.873, 25.0, 1.5),  # 1
    (-988.28, 22.657, None),
    (591.515, 25.02, 1.5),
    (288.196, 990.0, None),
    (-744.372, -479.502, "mirror"),  # 5
    (-131.046, -12.701, 1.5),
    (-83.678, -3.0, None),
    (-88.873, -53.909, 1.5),
    (742.557, -250.755, None),
    (2588.139, -20.0, 1.5),  # 10
    (24840.89, -376.15, None),
    (681.247, 376.15, "mirror"),
    (24840.89, 20.0, 1.5),
    (2588.139, 203.875, None),
    (277.553, 16.5, 1.5),  # 15
    (621.605, 0.05, None),
    (103.075, 61.334, 1.5),
    (74.101, 5.0, None),
    (81.631, 54.747, 1.5),
    (461.143, 9.946, None),  # 20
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
