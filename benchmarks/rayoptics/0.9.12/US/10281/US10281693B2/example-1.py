"""Relay lens 1:1 for changing the lens of a camera, NA 0.125, image circle 43 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it
DISTANCE = 3.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (800.0, 9.0, 1.816),  # 1
    (-200.0436, 1.0, None),
    (224.3002, 11.0, 1.816),
    (-73.9653, 66.7, None),
    (-58.3104, 4.0, 1.6134),  # 5
    (55.3768, 4.0, None),
    (367.6259, 12.1, 1.72916),
    (-70.6954, 0.2, None),
    (75.9884, 7.7, 1.603),
    (-241.3472, 1.2, None),  # 10
    (43.3465, 14.39, 1.49782),
    (-45.0, 4.7, 1.74077),
    (-35.0, 3.0, 1.6134),
    (29.0, 9.47, None),
    (0.0, 7.0, None),  # 15
    (-47.3614, 6.6, 1.6134),
    (57.3481, 5.5, 1.8081),
    (115.2202, 9.2, 1.603),
    (-48.2142, 0.2, None),
    (-608.5863, 3.0, 1.6134),  # 20
    (35.0378, 16.0, 1.59319),
    (-79.891, 1.4, None),
    (48.7887, 23.0, 1.603),
    (-74.7527, 4.0, 1.673),
    (-124.784, 21.92, None),  # 25
    (-34.4119, 5.0, 1.56384),
    (42.1197, 44.05, None),  # 27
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
