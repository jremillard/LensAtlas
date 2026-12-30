"""Projection lens, 9 elements, 66.2 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (-3916.141, 3.0, 1.60311),  # 1
    (45.381, 7.0, None),
    (69.227, 10.0, 1.60311),
    (-156.151, 10.0, None),
    (0.0, 18.0, 1.51633),  # 5
    (0.0, 18.0, 1.51633),
    (0.0, 5.0, None),
    (70.983, 8.25, 1.7725),
    (-157.324, 0.2, None),
    (87.114, 7.63, 1.7725),  # 10
    (-584.667, 4.02, None),
    (-156.887, 2.0, 1.80518),
    (44.403, 13.14, None),
    (-32.439, 2.0, 1.64769),
    (292.889, 5.98, None),  # 15
    (-76.981, 7.6, 1.7725),
    (-36.391, 0.2, None),
    (-2928.012, 4.66, 1.7725),
    (-192.366, 0.2, None),
    (83.26, 10.08, 1.7725),  # 20
    (-299.57, 4.97, None),
    (0.0, 56.0, 1.51633),
    (0.0, 1.948638, None),  # 23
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
