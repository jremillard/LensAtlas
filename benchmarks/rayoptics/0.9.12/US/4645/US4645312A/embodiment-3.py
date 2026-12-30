"""Camera lens, 6 elements, 100 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (41.9452, 7.3333, 1.883),  # 1
    (48.7535, 0.3333, None),
    (35.9194, 7.0, 1.883),
    (57.7933, 4.6667, None),
    (596.2729, 2.9026, 1.84666),  # 5
    (32.2834, 2.5543, None),
    (51.1059, 9.9157, 1.72),
    (-284.3712, 1.4667, None),
    (0.0, 10.9788, None),
    (623.4936, 15.6985, 1.8061),  # 10
    (-87.3058, 5.3328, None),
    (-50.1661, 4.6822, 1.58267),
    (-250.0457, 40.262244, None),  # 13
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
