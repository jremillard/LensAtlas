"""Stereo endoscope with relay lenses, embodiment 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.093  # no value depends on it
DISTANCE = 42.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.4, 1.7682),  # 1
    (0.0, 0.3, None),
    (2.4658, 0.563, 1.883),
    (0.7855, 0.453, None),
    (0.0, 0.4, 1.8061),  # 5
    (0.0, 3.34, 1.8061),
    (-2.7844, 0.3, None),
    (-4.5712, 0.4, 1.62004),
    (13.185, 0.73, 1.788),
    (-3.7741, 0.3, None),  # 10
    (6.2003, 1.949, 1.60311),
    (-1.6595, 0.409, 1.84666),
    (-2.4812, 0.306, None),
    (-2.3688, 0.4, 1.78472),
    (-82.9824, 0.4, 1.6968),  # 15
    (-7.6931, 7.5, None),
    (17.7721, 38.862, 1.51633),
    (-8.3001, 6.881, 1.85026),
    (-24.9616, 0.914, None),
    (36.2005, 1.0, 1.8061),  # 20
    (0.0, 10.265, 1.51633),
    (0.0, 1.0, 1.8061),
    (-36.2005, 0.914, None),
    (24.9616, 6.881, 1.85026),
    (8.3001, 38.862, 1.51633),  # 25
    (-17.7721, 10.0, None),
    (17.7721, 38.862, 1.51633),
    (-8.3001, 6.881, 1.85026),
    (-24.9616, 0.914, None),
    (36.2005, 1.0, 1.8061),  # 30
    (0.0, 10.265, 1.51633),
    (0.0, 1.0, 1.8061),
    (-36.2005, 0.914, None),
    (24.9616, 6.881, 1.85026),
    (8.3001, 38.862, 1.51633),  # 35
    (-17.7721, 10.0, None),
    (17.7721, 38.862, 1.51633),
    (-8.3001, 6.881, 1.85026),
    (-24.9616, 0.914, None),
    (36.2005, 1.0, 1.8061),  # 40
    (0.0, 10.265, 1.51633),
    (0.0, 1.0, 1.8061),
    (-36.2005, 0.914, None),
    (24.9616, 6.881, 1.85026),
    (8.3001, 38.862, 1.51633),  # 45
    (-17.7721, 5.0, None),  # 46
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


out = {}
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
