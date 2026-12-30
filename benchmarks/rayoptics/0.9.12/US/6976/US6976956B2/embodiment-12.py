"""Stereo endoscope with relay lenses, embodiment 12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.25  # no value depends on it
DISTANCE = 42.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.4, 1.7682),  # 1
    (0.0, 0.5, None),
    (-5.6176, 8.0, 1.883),
    (0.0, 8.0, 1.883),
    (-10.6525, 1.727, None),  # 5
    (225.1706, 1.024, 1.60311),
    (794.5057, 0.803, None),
    (7.7627, 3.448, 1.6968),
    (7.0551, 1.2, 1.84666),
    (6.6689, 1.754, None),  # 10
    (21.0094, 1.0, 1.84666),
    (5.2971, 3.637, 1.60311),
    (-17.1652, 0.3, None),
    (9.0345, 2.401, 1.72916),
    (40.5646, 12.0, None),  # 15
    (19.9468, 30.262, 1.51633),
    (-9.0769, 1.018, 1.85026),
    (-18.5715, 0.3, None),
    (34.7626, 3.093, 1.8061),
    (0.0, 19.606, 1.51633),  # 20
    (0.0, 3.093, 1.8061),
    (-34.7626, 0.3, None),
    (18.5715, 1.018, 1.85026),
    (9.0769, 30.262, 1.51633),
    (-19.9468, 14.0, None),  # 25
    (19.9468, 30.262, 1.51633),
    (-9.0769, 1.018, 1.85026),
    (-18.5715, 0.3, None),
    (34.7626, 3.093, 1.8061),
    (0.0, 19.606, 1.51633),  # 30
    (0.0, 3.093, 1.8061),
    (-34.7626, 0.3, None),
    (18.5715, 1.018, 1.85026),
    (9.0769, 30.262, 1.51633),
    (-19.9468, 14.0, None),  # 35
    (19.9468, 30.262, 1.51633),
    (-9.0769, 1.018, 1.85026),
    (-18.5715, 0.3, None),
    (34.7626, 3.093, 1.8061),
    (0.0, 19.606, 1.51633),  # 40
    (0.0, 3.093, 1.8061),
    (-34.7626, 0.3, None),
    (18.5715, 1.018, 1.85026),
    (9.0769, 30.262, 1.51633),
    (-19.9468, 19.0, None),  # 45
    (-11.8408, 5.82, 1.72916),
    (-9.1946, 0.3, None),
    (24.0775, 10.0, 1.618),
    (-26.2109, 7.0, 1.5927),
    (63.4749, 3.0, None),  # 50
    (-8.3204, 5.376, 1.7552),
    (-38.8722, 10.0, 1.72916),
    (-19.1304, 3.0, None),
    (-83.1506, 7.0, 1.816),
    (-41.8244, 8.346, None),  # 55
    (-26.1283, 4.325, 1.51633),
    (-7.8805, 4.552, 1.78472),
    (-14.488, 0.3, None),
    (31.7804, 5.0, 1.5725),
    (6326.3883, 36.032, None),  # 60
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
