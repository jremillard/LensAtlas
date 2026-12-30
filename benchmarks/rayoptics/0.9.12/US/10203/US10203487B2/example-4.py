"""Wide-angle lens, 10 elements, 1.725 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.086  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (16.697, 1.0, 1.91082),  # 1
    (8.491, 2.942, None),
    (15.687, 1.0, 1.91082),
    (6.074, 3.027, None),
    (155.505, 1.0, 1.8061),  # 5
    (8.0, 2.057, None),
    (-19.852, 1.0, 1.497),
    (12.824, 3.0, 1.80809),
    (-10.935, 5.128, None),
    (7.303, 1.481, 1.6516),  # 10
    (-11.041, 0.5, None),
    (0.0, 0.5, None),
    (-5.348, 1.884, 1.84666),
    (4.363, 3.0, 1.6228),
    (-5.063, 0.1, None),  # 15
    (14.44, 1.446, 1.62041),
    (-30.898, 0.1, None),
    (6.39, 1.488, 1.618),
    (13.496, 0.547, None),
    (0.0, 1.8, 1.51633),  # 20
    (0.0, 2.0, None),  # 21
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
