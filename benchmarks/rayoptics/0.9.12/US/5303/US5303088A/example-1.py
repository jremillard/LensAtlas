"""Camera lens, 7 elements, 86.32 mm, f/4.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (132.704, 4.0, 1.51633),  # 1
    (49.5, 22.47, None),
    (93.927, 7.95, 1.69895),
    (-326.91, 0.2, None),
    (153.193, 2.6, 1.62299),  # 5
    (32.26, 33.0, None),
    (0.0, 24.56, None),
    (50.597, 5.0, 1.51633),
    (71.406, 13.65, None),
    (-212.394, 2.3, 1.834),  # 10
    (62.858, 10.4, 1.51633),
    (-62.858, 0.2, None),
    (319.849, 7.2, 1.51633),
    (-71.648, 181.278413, None),  # 14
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
