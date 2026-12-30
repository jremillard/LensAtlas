"""Zoom lens, 18 elements, 11.3 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.56  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (101.819, 2.65, 1.80518),  # 1
    (47.457, 9.95, 1.51633),
    (-165.529, 0.15, None),
    (45.047, 6.1, 1.60311),
    (282.535, 1.0558, None),  # 5
    (208.567, 1.2, 1.7725),
    (18.282, 4.37, None),
    (-22.696, 1.1, 1.6968),
    (22.696, 3.2, 1.84666),
    (-421.934, 33.8465, None),  # 10
    (-26.413, 1.1, 1.6968),
    (-219.338, 3.175, None),
    (0.0, 1.3, None),
    (97.936, 5.2, 1.6968),
    (-25.605, 0.1, None),  # 15
    (33.769, 4.0, 1.6968),
    (-154.198, 2.13, None),
    (-28.657, 1.4, 1.80518),
    (214.951, 0.1, None),
    (22.532, 5.17, 1.63854),  # 20
    (-125.382, 1.5, None),
    (95.214, 1.2, 1.7725),
    (16.772, 1.21, None),
    (26.094, 3.15, 1.72342),
    (0.0, 14.0, None),  # 25
    (-40.41785, 3.5, 1.509),
    (0.0, 2.0, 1.80518),
    (16.826, 1.57, None),
    (48.233, 3.4, 1.7725),
    (-46.395, 0.1, None),  # 30
    (14.787, 5.0, 1.7725),
    (-165.466, 2.0, None),
    (0.0, 6.0, 1.51633),
    (0.0, 1.952766, None),  # 34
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
