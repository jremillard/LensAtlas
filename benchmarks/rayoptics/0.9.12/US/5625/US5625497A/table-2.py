"""Camera lens, 7 elements, 5.31 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.27  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (9.954, 1.0, 1.804),  # 1
    (3.89, 1.32, None),
    (52.299, 2.47, 1.51742),
    (-18.963, 0.88, None),
    (7.505, 2.42, 1.7725),  # 5
    (-9.7, 0.7, None),
    (0.0, 1.66, None),
    (-4.732, 0.7, 1.84666),
    (6.704, 0.17, None),
    (18.734, 2.27, 1.7725),  # 10
    (-4.847, 0.1, None),
    (9.428, 3.04, 1.7725),
    (-24.851, 2.56, None),
    (0.0, 1.29, 1.51633),
    (0.0, -0.0009820801, None),  # 15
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
