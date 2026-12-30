"""Telephoto lens, 9 elements, 300 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (99.479, 3.0, 1.72916),  # 1
    (284.343, 0.09, None),
    (80.594, 5.73, 1.65844),
    (-261.667, 0.55, None),
    (-256.555, 2.0, 1.72047),  # 5
    (91.048, 81.43, None),
    (153.938, 1.99, 1.755),
    (59.318, 0.7, None),
    (105.719, 3.0, 1.53256),
    (-74.627, 0.03, None),  # 10
    (-88.767, 2.0, 1.755),
    (145.415, 15.74, None),
    (77.361, 3.0, 1.757),
    (192.183, 22.49, None),
    (-48.198, 2.0, 1.58267),  # 15
    (-104.443, 5.34, None),
    (124.607, 3.0, 1.757),
    (1998.296, 103.116091, None),  # 18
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
