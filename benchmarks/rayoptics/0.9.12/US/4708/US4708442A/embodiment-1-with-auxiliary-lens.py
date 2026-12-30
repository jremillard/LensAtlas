"""Photographic lens, 7 elements, 41.4 mm, f/4.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (14.9797, 3.0523, 1.6968),  # 1
    (49.9217, 1.651, None),
    (-43.5413, 1.177, 1.78472),
    (48.9441, 2.7464, None),
    (63.3544, 3.1692, 1.70154),  # 5
    (-33.4777, 0.3413, None),
    (0.0, 2.3213, None),
    (-34.549, 1.6106, 1.883),
    (-8.6019, 0.2, None),
    (-7.96, 0.9386, 1.5927),  # 10
    (-42.9467, 1.525, None),
    (-10.2276, 1.0648, 1.7432),
    (-32.0486, 0.2143, None),
    (-83.898, 1.1, 1.834),
    (-29.0152, 25.20945, None),  # 15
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
