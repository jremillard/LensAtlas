"""Wide-angle lens, 11 elements, 14.4 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.72  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (48.486, 2.2, 1.7725),  # 1
    (22.701, 8.05, None),
    (69.096, 1.7, 1.7725),
    (27.862, 5.65, None),
    (239.414, 5.3, 1.7847),  # 5
    (-64.56, 7.99, None),
    (55.641, 1.44, 1.713),
    (22.697, 6.64, 1.51633),
    (-33.213, 0.11, None),
    (25.92, 1.0, 1.804),  # 10
    (9.065, 2.57, None),
    (29.862, 4.0, 1.7847),
    (-121.22, 1.62, None),
    (-14.49, 6.0, 1.48749),
    (-13.318, 4.84, None),  # 15
    (-32.744, 5.0, 1.7847),
    (40.203, 0.97, None),
    (139.711, 4.11, 1.497),
    (-15.419, 0.1, None),
    (103.826, 3.88, 1.48749),  # 20
    (-20.796, 36.152755, None),  # 21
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
