"""Microscope objective 100x, NA 0.95, dry. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.09  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (10.1181, 1.7, 1.80518),  # 1
    (-9.341, 1.5744, 1.7725),
    (5.3868, 4.5626, None),
    (-5.2173, 1.8812, 1.7865),
    (9.4136, 3.2, 1.497),  # 5
    (-4.5949, 1.0, None),
    (-4.696, 1.0001, 1.51633),
    (9.4406, 5.5, 1.43875),
    (-5.5507, 1.3, 1.52944),
    (-13.4472, 0.2, None),  # 10
    (147.8112, 2.5, 1.56907),
    (-15.2753, 0.3, None),
    (18.4308, 5.2, 1.43875),
    (-9.2329, 1.2, 1.6134),
    (-57.3942, 0.2, None),  # 15
    (9.6473, 6.2, 1.43875),
    (-10.2264, 1.0, 1.52944),
    (64.2877, 0.2, None),
    (7.6238, 5.5, 1.618),
    (-7.1166, 1.1, 1.6134),  # 20
    (10.6925, 0.1416, None),
    (2.1326, 1.77, 1.883),
    (2.2936, 0.77, None),  # 23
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
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
