"""Zoom lens of a video camera at one setting, 12 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 0.6  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (150.76, 2.8, 1.80518),  # 1
    (87.61, 14.5, 1.618),
    (-685.601, 0.2, None),
    (92.459, 8.0, 1.497),
    (247.372, 2.0, None),  # 5
    (345.6, 2.0, 1.618),
    (51.954, 4.8, None),
    (0.0, 6.0, 1.84666),
    (-76.291, 2.0, 1.72),
    (-152.991, 2.0, None),  # 10
    (-65.5, 1.8, 1.72916),
    (82.0, 63.375, None),
    (-68.0, 1.6, 1.61772),
    (17.416, 2.9, 1.80518),
    (35.459, 41.425, None),  # 15
    (0.0, 0.5, 1.51633),
    (0.0, 1.0, None),
    (0.0, 3.0, None),
    (123.0, 3.5, 1.804),
    (-123.0, 0.1, None),  # 20
    (99.0, 3.3, 1.6968),
    (-1154.546, 0.1, None),
    (61.697, 7.0, 1.48749),
    (-51.212, 1.5, 1.80518),
    (200.755, 0.1, None),  # 25
    (26.525, 4.8, 1.497),
    (61.254, 13.3, None),
    (20.675, 2.4, 1.7495),
    (14.0, 11.0, None),
    (27.915, 3.7, 1.51633),  # 30
    (-98.79, 19.82, None),  # 31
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


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
