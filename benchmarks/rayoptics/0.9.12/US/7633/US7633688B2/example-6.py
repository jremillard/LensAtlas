"""Wide-angle lens, 7 elements, 1.25 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.063  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (19.3535, 1.0, 1.7859),  # 1
    (4.0773, 2.76, None),
    (9.0859, 1.0, 1.6516),
    (2.7499, 2.2, None),
    (-118.2435, 1.0, 1.62041),  # 5
    (3.9697, 1.0, None),
    (27.201, 2.3, 1.80518),
    (-4.6638, 1.698, None),
    (0.0, 1.442, None),
    (38.9491, 1.0, 1.78472),  # 10
    (2.7504, 3.4, 1.60311),
    (-4.5678, 0.2, None),
    (7.0225, 2.0, 1.48749),
    (-18.9282, 1.379, None),
    (0.0, 2.081, 1.51633),  # 15
    (0.0, 0.52, None),
    (0.0, 0.52, 1.51633),
    (0.0, 0.5, None),  # 18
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
