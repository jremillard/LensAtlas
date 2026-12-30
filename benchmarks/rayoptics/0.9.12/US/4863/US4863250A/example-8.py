"""Laser scanning lens, 8 elements, 750.51 mm, f/50. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (-104.848, 18.01, 1.51112),  # 1
    (1227.93, 38.0, 1.72342),
    (-495.112, 4.55, None),
    (-568.344, 40.0, 1.48749),
    (-195.633, 17.17, None),  # 5
    (-953.79, 13.0, 1.80518),
    (777.368, 10.59, None),
    (948.224, 51.19, 1.48749),
    (-337.32, 1.5, None),
    (2331.561, 33.29, 1.6968),  # 10
    (-752.8, 978.03, None),
    (0.0, 50.0, 1.51633),
    (-2269.202, 8.0, None),
    (2269.202, 50.0, 1.51633),
    (0.0, 79.1669, None),  # 15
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
