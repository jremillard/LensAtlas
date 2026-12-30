"""Stereo endoscope with relay lenses, embodiment 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.28  # no value depends on it
DISTANCE = 42.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.4, 1.7682),  # 1
    (0.0, 0.3, None),
    (2.8586, 1.0, 1.883),
    (0.7279, 0.466, None),
    (0.0, 0.4, 1.883),  # 5
    (0.0, 2.216, 1.883),
    (-2.9043, 0.3, None),
    (-5.6042, 0.4, 1.62004),
    (5.6154, 0.888, 1.788),
    (-3.6606, 0.3, None),  # 10
    (7.1344, 1.764, 1.618),
    (-1.7751, 0.597, 1.84666),
    (-2.5646, 0.302, None),
    (-2.1629, 0.4, 1.78472),
    (-4.7832, 0.4, 1.6968),  # 15
    (-3.9862, 7.5, None),
    (18.1763, 37.73, 1.51633),
    (-8.552, 6.67, 1.85026),
    (-23.4978, 0.3, None),
    (39.124, 1.0, 1.8061),  # 20
    (0.0, 10.0, 1.51633),
    (0.0, 1.0, 1.8061),
    (-39.124, 0.3, None),
    (23.4978, 6.67, 1.85026),
    (8.552, 37.73, 1.51633),  # 25
    (-18.1763, 10.0, None),
    (18.1763, 37.73, 1.51633),
    (-8.552, 6.67, 1.85026),
    (-23.4978, 0.3, None),
    (39.124, 1.0, 1.8061),  # 30
    (0.0, 10.0, 1.51633),
    (0.0, 1.0, 1.8061),
    (-39.124, 0.3, None),
    (23.4978, 6.67, 1.85026),
    (8.552, 37.73, 1.51633),  # 35
    (-18.1763, 10.0, None),
    (18.1763, 37.73, 1.51633),
    (-8.552, 6.67, 1.85026),
    (-23.4978, 0.3, None),
    (39.124, 1.0, 1.8061),  # 40
    (0.0, 10.0, 1.51633),
    (0.0, 1.0, 1.8061),
    (-39.124, 0.3, None),
    (23.4978, 6.67, 1.85026),
    (8.552, 37.73, 1.51633),  # 45
    (-18.1763, 15.0, None),
    (-15.9408, 7.0, 1.816),
    (-10.5614, 1.898, None),
    (20.0434, 1.0, 1.72916),
    (11.2226, 1.852, 1.7552),  # 50
    (8.3607, 6.099, None),
    (-24.1926, 3.535, 1.5927),
    (9.6335, 9.958, 1.618),
    (-27.0337, 0.3, None),
    (22.5105, 7.0, 1.72916),  # 55
    (317.0029, 102.172, None),  # 56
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
