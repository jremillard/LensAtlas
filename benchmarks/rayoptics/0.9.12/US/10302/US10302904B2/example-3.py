"""Miniature camera lens, 6 elements, 4.874 mm, f/2.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.24  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (1.6967, 0.7664, 1.546),  # 1
    (9.3957, 0.1052, None),
    (-17.4231, 0.2307, 1.667),
    (7.0505, 0.1466, None),
    (4.3247, 0.3351, 1.656),  # 5
    (5.8699, 0.3023, None),
    (-28.9448, 0.457, 1.546),
    (-22.876, 0.4661, None),
    (104.5584, 0.6603, 1.656),
    (12.1587, 0.1362, None),  # 10
    (2.4, 0.8006, 1.536),
    (1.8708, 0.21, None),
    (0.0, 0.21, 1.518),
    (0.0, 0.7957, None),  # 14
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
