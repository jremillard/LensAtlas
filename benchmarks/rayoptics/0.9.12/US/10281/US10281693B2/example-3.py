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
    (800.0, 5.0, 1.738),  # 1
    (158.0586, 1.0, None),
    (116.9771, 15.0, 1.816),
    (-53.0103, 58.51, None),
    (-39.3958, 4.0, 1.6134),  # 5
    (88.2832, 4.0, None),
    (-394.357, 12.1, 1.72916),
    (-69.6984, 0.2, None),
    (88.828, 7.7, 1.603),
    (-164.197, 0.2, None),  # 10
    (43.2243, 16.64, 1.49782),
    (-30.2572, 4.7, 1.6727),
    (-23.2532, 3.5, 1.6134),
    (34.2771, 7.79, None),
    (0.0, 12.2, None),  # 15
    (-73.0899, 4.5, 1.6134),
    (53.8337, 8.36, 1.8081),
    (89.6646, 13.94, 1.59319),
    (-52.2802, 1.4, None),
    (75.0836, 20.0, 1.59319),  # 20
    (-55.0, 4.0, 1.6134),
    (-186.878, 1.4, None),
    (52.0327, 18.0, 1.59319),
    (-50.0, 4.0, 1.6134),
    (996.0024, 15.5, None),  # 25
    (-64.8647, 5.0, 1.56384),
    (27.6331, 44.8, None),  # 27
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
