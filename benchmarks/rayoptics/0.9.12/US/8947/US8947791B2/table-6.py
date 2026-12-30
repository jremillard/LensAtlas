"""Camera lens, 23 elements, 35.9 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (53.948, 1.2, 1.847),  # 1
    (37.877, 0.01, 1.514),
    (37.877, 5.9, 1.497),
    (218.251, 0.1, None),
    (39.844, 5.0, 1.497),  # 5
    (475.052, 1.2, None),
    (90.808, 2.714, 1.847),
    (-40.508, 0.01, 1.514),
    (-40.508, 0.9, 1.729),
    (43.336, 2.57, None),  # 10
    (-136.619, 0.9, 1.881),
    (30.108, 0.01, 1.514),
    (30.108, 1.484, 1.946),
    (61.714, 2.127, None),
    (-32.938, 0.8, 1.911),  # 15
    (86.936, 11.463, None),
    (94.18, 2.785, 1.773),
    (-30.256, 3.119, None),
    (-23.4, 1.0, 1.847),
    (-34.562, 15.771, None),  # 20
    (0.0, 1.0, None),
    (25.416, 3.186, 1.729),
    (-57.238, 0.4, None),
    (28.808, 3.157, 1.497),
    (-24.62, 0.01, 1.514),  # 25
    (-24.62, 1.0, 1.847),
    (52.227, 2.591, None),
    (-50.109, 2.55, 1.847),
    (-14.241, 0.01, 1.514),
    (-14.241, 0.8, 1.723),  # 30
    (30.305, 3.11, None),
    (54.1, 2.164, 1.762),
    (-53.0, 14.388, None),
    (-17.653, 0.9, 1.911),
    (-41.9, 0.3, None),  # 35
    (44.4, 2.172, 1.904),
    (-13130.987, 11.0, None),
    (0.0, 4.2, 1.517),
    (0.0, 1.0, None),  # 39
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
