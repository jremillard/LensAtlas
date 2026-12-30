"""Laser scanning lens, 7 elements, 750.68 mm, f/50. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (-109.779, 12.87, 1.61405),  # 1
    (-708.195, 10.11, None),
    (-297.934, 37.43, 1.48749),
    (-171.096, 4.36, None),
    (1454.764, 27.87, 1.6968),  # 5
    (-206.712, 39.87, None),
    (1288.277, 21.46, 1.48749),
    (-754.37, 57.19, None),
    (-209.172, 13.0, 1.74),
    (-580.912, 618.41, None),  # 10
    (0.0, 84.79, 1.51633),
    (-1086.565, 8.0, None),
    (1086.565, 84.79, 1.51633),
    (0.0, 132.8937, None),  # 14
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
