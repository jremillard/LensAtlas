"""Relay lens 1:1 for changing the lens of a camera, NA 0.125, image circle 43 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it
DISTANCE = 3.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 10.0, 1.816),  # 1
    (-47.002, 22.5, None),
    (0.0, 45.7, None),
    (0.0, 22.5, None),
    (65.464, 4.05, 1.6134),  # 5
    (39.623, 4.0, None),
    (66.819, 10.05, 1.72916),
    (-160.956, 0.2, None),
    (31.604, 8.0, 1.49782),
    (-48.713, 6.0, 1.6134),  # 10
    (25.641, 3.5, None),
    (0.0, 3.5, None),
    (-38.229, 11.2, 1.6134),
    (38.229, 5.5, 1.8081),
    (76.42, 8.9, 1.59319),  # 15
    (-45.153, 0.2, None),
    (-70.031, 3.9, 1.6134),
    (34.993, 19.95, 1.59319),
    (-62.19, 1.4, None),
    (58.411, 19.0, 1.603),  # 20
    (-68.336, 6.0, 1.6134),
    (-193.973, 0.5, None),
    (54.218, 10.05, 1.72916),
    (102.758, 17.45, None),
    (-53.529, 3.9, 1.56384),  # 25
    (26.828, 45.4, None),  # 26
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
out["m"] = magnification(lens)
out["image"] = focus(lens)
out["exp"] = None  # this program cannot calculate it
print(json.dumps(out))
