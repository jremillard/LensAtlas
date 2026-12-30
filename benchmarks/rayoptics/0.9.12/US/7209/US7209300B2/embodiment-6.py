"""Camera lens, 10 elements, 8.24 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.41  # no value depends on it
DISTANCE = 252.255  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (43.537, 1.5, 1.804),  # 1
    (12.507, 4.2, None),
    (87.408, 4.33, 1.84666),
    (-40.49, 2.96, None),
    (39.135, 1.0, 1.816),  # 5
    (9.466, 5.28, None),
    (19.56, 1.0, 1.80518),
    (10.12, 6.55, 1.72),
    (-14.587, 8.12, None),
    (-7.375, 1.0, 1.6727),  # 10
    (266.274, 5.82, 1.7725),
    (-11.482, 0.1, None),
    (195.964, 1.0, 1.84666),
    (17.093, 1.09, None),
    (79.909, 3.34, 1.618),  # 15
    (-20.55, 0.1, None),
    (16.344, 4.25, 1.7725),
    (-140.307, 1.5, None),
    (0.0, 0.75, 1.51633),
    (0.0, 9.806909, None),  # 20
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
