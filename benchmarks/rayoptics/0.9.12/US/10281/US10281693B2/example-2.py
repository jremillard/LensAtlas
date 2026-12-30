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
    (0.0, 9.0, 1.816),  # 1
    (-51.5089, 1.0, None),
    (105.0, 5.0, 1.816),
    (173.0571, 80.44, None),
    (70.8043, 3.0, 1.6134),  # 5
    (37.3171, 5.0, None),
    (79.3434, 10.0, 1.72916),
    (-217.8876, 0.2, None),
    (37.6569, 10.55, 1.49782),
    (-35.6797, 7.7, 1.6134),  # 10
    (31.6997, 3.4, None),
    (0.0, 5.5, None),
    (-31.7526, 6.6, 1.6134),
    (54.7717, 5.5, 1.8081),
    (151.5919, 10.36, 1.603),  # 15
    (-42.6892, 0.2, None),
    (-255.386, 4.0, 1.6134),
    (46.7755, 17.0, 1.59319),
    (-76.3925, 1.4, None),
    (60.0, 19.0, 1.59319),  # 20
    (-47.098, 6.0, 1.6134),
    (-205.7179, 0.5, None),
    (94.098, 10.0, 1.72916),
    (439.4193, 23.15, None),
    (-40.1367, 5.0, 1.56384),  # 25
    (33.1433, 44.0, None),  # 26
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
