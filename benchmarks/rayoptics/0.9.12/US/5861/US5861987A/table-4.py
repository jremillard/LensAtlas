"""Stereo endoscope that splits the light behind the relay lenses, second embodiment. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.31  # no value depends on it
DISTANCE = 40.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 1.0, 1.51633),  # 1
    (0.0, 0.3, None),
    (0.0, 1.5, 1.72916),
    (4.456, 2.5, None),
    (0.0, 22.02, 1.883),  # 5
    (0.0, 5.39, 1.883),
    (-10.399, 1.02, None),
    (-8.619, 2.0, 1.62004),
    (0.0, 3.5, 1.788),
    (-14.168, 2.28, None),  # 10
    (24.181, 6.14, 1.51633),
    (-11.747, 3.0, 1.78472),
    (0.0, 8.65, None),
    (38.289, 3.0, 1.59551),
    (11.422, 6.0, 1.51633),  # 15
    (-19.272, 10.0, None),
    (17.756, 32.5, 1.51633),
    (-9.403, 1.5, 1.801),
    (-18.636, 0.5, None),
    (36.09, 2.0, 1.72916),  # 20
    (0.0, 22.0, 1.51633),
    (0.0, 2.0, 1.72916),
    (-36.09, 0.5, None),
    (18.636, 1.5, 1.801),
    (9.403, 32.5, 1.51633),  # 25
    (-17.756, 10.0, None),
    (17.756, 32.5, 1.51633),
    (-9.403, 1.5, 1.801),
    (-18.636, 0.5, None),
    (36.09, 2.0, 1.72916),  # 30
    (0.0, 22.0, 1.51633),
    (0.0, 2.0, 1.72916),
    (-36.09, 0.5, None),
    (18.636, 1.5, 1.801),
    (9.403, 32.5, 1.51633),  # 35
    (-17.756, 20.95, None),
    (51.24, 4.9, 1.72916),
    (-30.808, 0.35, None),
    (15.166, 4.93, 1.617),
    (47.26, 1.65, 1.5927),  # 40
    (10.61, 7.0, None),
    (-8.871, 2.07, 1.7552),
    (-42.795, 7.38, 1.6968),
    (-13.948, 0.48, None),
    (0.0, 4.7, 1.804),  # 45
    (-45.751, 8.66, None),
    (0.0, 31.26, None),
    (47.104, 3.5, 1.51633),
    (-22.015, 1.5, 1.78472),
    (-48.137, 1.0, None),  # 50
    (79.158, 3.0, 1.5725),
    (-79.158, 32.174, None),  # 52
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
