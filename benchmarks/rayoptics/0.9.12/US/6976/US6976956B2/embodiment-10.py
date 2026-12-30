"""Stereo endoscope with relay lenses, embodiment 10. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.25  # no value depends on it
DISTANCE = 42.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.4, 1.7682),  # 1
    (0.0, 0.5, None),
    (-15.1509, 0.5, 1.883),
    (1.8541, 0.4, None),
    (0.0, 1.471, 1.8061),  # 5
    (0.0, 8.0, 1.8061),
    (-6.34, 0.3, None),
    (29.8778, 6.98, 1.60311),
    (-76.5455, 2.0, None),
    (11.8863, 12.0, 1.60311),  # 10
    (-14.2286, 1.0, 1.84666),
    (6.6719, 1.327, None),
    (16.2399, 1.0, 1.84666),
    (6.8781, 2.641, 1.60311),
    (-16.3999, 0.3, None),  # 15
    (9.6243, 2.045, 1.72916),
    (42.1473, 12.0, None),
    (20.3224, 28.648, 1.51633),
    (-9.127, 1.0, 1.85026),
    (-17.5105, 0.3, None),  # 20
    (37.3211, 2.038, 1.8061),
    (0.0, 25.393, 1.51633),
    (0.0, 2.038, 1.8061),
    (-37.3211, 0.3, None),
    (17.5105, 1.0, 1.85026),  # 25
    (9.127, 28.648, 1.51633),
    (-20.3224, 14.0, None),
    (20.3224, 28.648, 1.51633),
    (-9.127, 1.0, 1.85026),
    (-17.5105, 0.3, None),  # 30
    (37.3211, 2.038, 1.8061),
    (0.0, 25.393, 1.51633),
    (0.0, 2.038, 1.8061),
    (-37.3211, 0.3, None),
    (17.5105, 1.0, 1.85026),  # 35
    (9.127, 28.648, 1.51633),
    (-20.3224, 14.0, None),
    (20.3224, 28.648, 1.51633),
    (-9.127, 1.0, 1.85026),
    (-17.5105, 0.3, None),  # 40
    (37.3211, 2.038, 1.8061),
    (0.0, 25.393, 1.51633),
    (0.0, 2.038, 1.8061),
    (-37.3211, 0.3, None),
    (17.5105, 1.0, 1.85026),  # 45
    (9.127, 28.648, 1.51633),
    (-20.3224, 17.0, None),
    (-14.8821, 2.846, 1.72916),
    (-8.8016, 0.3, None),
    (15.1352, 4.084, 1.618),  # 50
    (-7.3338, 1.0, 1.5927),
    (9.5056, 4.0, None),
    (-16.8952, 2.0, 1.7552),
    (-13.2379, 2.0, 1.72916),
    (-23.2387, 0.3, None),  # 55
    (22.9913, 2.0, 1.816),
    (89.7162, 15.0, None),
    (0.0, 6.0, None),
    (0.0, 4.0, None),
    (22.5828, 1.0, 1.78472),  # 60
    (6.1627, 3.276, 1.55963),
    (9.4965, 1.747, None),
    (13.6433, 3.041, 1.60311),
    (-11.698, 29.78, None),  # 64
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
