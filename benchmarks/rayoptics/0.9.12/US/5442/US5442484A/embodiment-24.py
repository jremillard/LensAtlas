"""Projection television lens with gap for a mirror, 41.09 mm F/4.5, embodiment 24. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (230.79216, 25.38, 1.6968),  # 1
    (2311.34846, 0.1, None),
    (256.97749, 2.4, 1.61293),
    (70.07194, 16.36, None),
    (375.71609, 2.4, 1.63854),  # 5
    (52.65455, 88.23, None),
    (479.9176, 50.0, 1.80518),
    (-125.41794, 1.64, None),
    (0.0, 64.29, None),
    (-101.85108, 13.84, 1.80518),  # 10
    (85.33577, 22.52, 1.734),
    (-91.14216, 0.1, None),
    (1107.96055, 7.29, 1.6935),
    (-250.34875, 0.33, None),
    (162.38709, 24.48, 1.6935),  # 15
    (-7552.93986, 20.0, None),
    (0.0, 71.0, 1.5168),
    (0.0, 16.43764, None),  # 18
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
