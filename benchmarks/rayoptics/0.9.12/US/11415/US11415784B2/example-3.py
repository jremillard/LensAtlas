"""Lens, 10 elements, 15.7346 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.79  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (63.3846, 8.4675, 1.5168),  # 1
    (163.7895, 0.2597, None),
    (37.9386, 7.9221, 1.717),
    (15.931, 7.8442, None),
    (0.0, 2.4935, 1.71299),  # 5
    (18.2839, 16.0779, None),
    (44.2059, 1.0, 1.79952),
    (13.0, 6.8182, 1.79952),
    (-106.5063, 14.4675, None),
    (0.0, 5.7403, None),  # 10
    (-147.6468, 6.0779, 1.52249),
    (-37.6592, 0.2597, None),
    (158.2462, 7.7403, 1.497),
    (-18.5325, 2.1039, 1.78472),
    (-45.2705, 0.2597, None),  # 15
    (37.0662, 7.4805, 1.71299),
    (-86.9481, 2.2078, 1.76182),
    (0.0, 5.1948, None),
    (0.0, 1.2987, 1.51633),
    (0.0, 19.4878, None),  # 20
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
