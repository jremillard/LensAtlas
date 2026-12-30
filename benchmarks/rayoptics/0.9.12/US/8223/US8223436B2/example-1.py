"""Tele extender behind the lens, 9 elements, 2 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.0  # no value depends on it
DISTANCE = -49.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (85.911, 1.2, 1.83481),  # 1
    (19.084, 7.8, 1.59551),
    (-62.129, 4.42, None),
    (-94.475, 1.2, 1.7725),
    (16.798, 11.2, 1.65412),  # 5
    (-21.079, 1.2, 1.7725),
    (56.504, 2.18, None),
    (48.089, 4.36, 1.69895),
    (-123.608, 1.7, None),
    (-39.122, 1.2, 1.92286),  # 10
    (-1369.218, 2.29, None),
    (-187.967, 6.57, 1.65412),
    (-24.27, 0.15, None),
    (-85.052, 1.5, 1.7725),
    (-1401.904, 57.31, None),  # 15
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
out["bf"] = focus(lens)
print(json.dumps(out))
