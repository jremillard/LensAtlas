"""Reproduction lens, 7 elements, 100 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (98.32, 22.17, 1.6935),  # 1
    (555.26, 0.13, None),
    (46.067, 21.33, 1.6935),
    (643.3, 4.17, 1.62364),
    (26.048, 32.45, None),  # 5
    (-28.681, 5.83, 1.69895),
    (127.04, 15.92, 1.6935),
    (-47.433, 0.2, None),
    (-449.49, 9.17, 1.6935),
    (-65.928, 0.17, None),  # 10
    (144.747, 9.17, 1.6935),
    (-285.68, 26.35, None),
    (0.0, 38.67, 1.51633),
    (0.0, 7.82732, None),  # 14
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
