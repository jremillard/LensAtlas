"""Telephoto lens, 9 elements, 100 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (67.5238, 8.0005, 1.497),  # 1
    (-341.5027, 0.2021, None),
    (42.0768, 6.4008, 1.497),
    (188.8117, 2.2019, None),
    (283.5226, 3.2018, 1.64769),  # 5
    (48.4993, 14.0014, None),
    (30.054, 4.8014, 1.72),
    (42.1419, 2.8022, None),
    (21.1592, 2.0, 1.54072),
    (16.0385, 6.3999, None),  # 10
    (-69.5224, 1.6014, 1.51454),
    (23.8321, 3.2, 1.713),
    (33.1194, 12.4018, None),
    (72.6487, 1.6006, 1.70154),
    (34.1003, 3.2, 1.6935),  # 15
    (-72.2298, 35.799697, None),  # 16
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
