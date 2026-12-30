"""Camera lens, 10 elements, 8.24 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.41  # no value depends on it
DISTANCE = 252.921  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (31.514, 1.53, 1.7725),  # 1
    (10.902, 4.55, None),
    (102.28, 2.77, 1.80518),
    (-43.35, 0.1, None),
    (33.5, 1.48, 1.7725),  # 5
    (10.968, 6.53, None),
    (43.58, 8.01, 1.8044),
    (-10.075, 1.04, 1.84666),
    (-15.658, 8.25, None),
    (-8.369, 1.0, 1.6668),  # 10
    (14.0, 6.72, 1.7725),
    (-14.248, 0.11, None),
    (69.32, 1.0, 1.84666),
    (16.256, 1.44, None),
    (152.24, 3.34, 1.618),  # 15
    (-19.85, 0.1, None),
    (16.331, 4.18, 1.7725),
    (-184.409, 1.5, None),
    (0.0, 0.75, 1.51633),
    (0.0, 9.798921, None),  # 20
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
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
