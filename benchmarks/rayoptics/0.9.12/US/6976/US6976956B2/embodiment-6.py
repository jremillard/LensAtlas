"""Stereo endoscope with relay lenses, embodiment 6. RayOptics 0.9.12.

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
    (2.5311, 1.0, 1.883),
    (0.6002, 0.483, None),
    (0.0, 0.492, 1.883),  # 5
    (0.0, 2.925, 1.883),
    (-2.9244, 0.3, None),
    (-20.111, 0.5, 1.62004),
    (10.9637, 0.607, 1.788),
    (-6.2777, 0.3, None),  # 10
    (6.1192, 1.86, 1.618),
    (-1.8981, 0.81, 1.84666),
    (-2.7109, 0.302, None),
    (-2.2811, 0.4, 1.78472),
    (-13.8892, 1.289, 1.6968),  # 15
    (-5.43, 7.5, None),
    (18.4228, 37.662, 1.51633),
    (-8.3677, 6.665, 1.85026),
    (-24.4094, 0.3, None),
    (35.7941, 1.0, 1.8061),  # 20
    (0.0, 10.0, 1.51633),
    (0.0, 1.0, 1.8061),
    (-35.7941, 0.3, None),
    (24.4094, 6.665, 1.85026),
    (8.3677, 37.662, 1.51633),  # 25
    (-18.4228, 10.0, None),
    (18.4228, 37.662, 1.51633),
    (-8.3677, 6.665, 1.85026),
    (-24.4094, 0.3, None),
    (35.7941, 1.0, 1.8061),  # 30
    (0.0, 10.0, 1.51633),
    (0.0, 1.0, 1.8061),
    (-35.7941, 0.3, None),
    (24.4094, 6.665, 1.85026),
    (8.3677, 37.662, 1.51633),  # 35
    (-18.4228, 10.0, None),
    (18.4228, 37.662, 1.51633),
    (-8.3677, 6.665, 1.85026),
    (-24.4094, 0.3, None),
    (35.7941, 1.0, 1.8061),  # 40
    (0.0, 10.0, 1.51633),
    (0.0, 1.0, 1.8061),
    (-35.7941, 0.3, None),
    (24.4094, 6.665, 1.85026),
    (8.3677, 37.662, 1.51633),  # 45
    (-18.4228, 5.0, None),
    (0.0, 11.0, None),
    (-10.3813, 5.655, 1.816),
    (-8.889, 0.483, None),
    (7.4696, 3.769, 1.72916),  # 50
    (181.6429, 2.093, 1.7552),
    (4.446, 3.047, None),
    (-30.7603, 1.001, 1.5927),
    (41.5845, 1.706, 1.618),
    (-17.8259, 0.342, None),  # 55
    (7.79775, 5.749, 1.72916),
    (12.6259, 39.986, None),  # 57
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
