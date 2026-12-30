"""Camera lens, 5 elements, 7 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.35  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (70.1908, 1.0, 1.6968),  # 1
    (4.9513, 2.5481, None),
    (0.0, 6.72, 1.8061),
    (0.0, 1.0, None),
    (0.0, 0.0, None),  # 5
    (18.2502, 2.2548, 1.68893),
    (-9.1197, 0.2, None),
    (7.2655, 2.824, 1.51633),
    (-6.4272, 2.5415, 1.80518),
    (5.9255, 1.7694, None),  # 10
    (20.6717, 2.2502, 1.6968),
    (-8.2429, 4.6099, None),
    (0.0, 4.53, 1.54771),
    (0.0, 0.8, 1.5242),
    (0.0, 1.000331, None),  # 15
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
