"""Camera lens, 9 elements, 300 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (93.92, 4.0, 1.72),  # 1
    (205.05, 0.09, None),
    (95.32, 6.0, 1.60562),
    (-194.72, 0.09, None),
    (-202.36, 3.0, 1.72),  # 5
    (141.0, 96.31, None),
    (218.37, 2.0, 1.755),
    (55.82, 2.6, None),
    (131.62, 4.0, 1.53256),
    (-90.25, 0.09, None),  # 10
    (-118.96, 2.0, 1.755),
    (395.84, 21.01, None),
    (69.01, 3.0, 1.757),
    (207.19, 3.53, None),
    (-52.22, 2.0, 1.58267),  # 15
    (603.9, 4.88, None),
    (75.77, 3.0, 1.757),
    (467.71, 93.298345, None),  # 18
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
