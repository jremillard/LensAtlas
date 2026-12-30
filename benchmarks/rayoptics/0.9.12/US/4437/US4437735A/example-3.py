"""Wide-angle lens, 13 elements, 100 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (184.76, 31.71, 1.618),  # 1
    (439.81, 0.73, None),
    (132.49, 7.8, 1.7725),
    (56.06, 32.0, None),
    (179.46, 5.85, 1.82249),  # 5
    (64.15, 15.89, None),
    (196.34, 13.66, 1.80518),
    (-1137.68, 4.88, None),
    (215.95, 4.88, 1.7725),
    (96.96, 10.51, None),  # 10
    (162.98, 17.07, 1.80518),
    (-324.22, 33.25, 1.4954),
    (-78.04, 8.29, None),
    (2233.96, 24.39, 1.79952),
    (-63.41, 4.88, 1.8061),  # 15
    (204.84, 14.2, None),
    (-139.35, 4.88, 1.883),
    (146.34, 24.39, 1.497),
    (-121.89, 0.73, None),
    (1772.8, 19.51, 1.7725),  # 20
    (-172.03, 0.73, None),
    (-2469.11, 20.49, 1.7725),
    (-181.21, 178.048816, None),  # 23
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
