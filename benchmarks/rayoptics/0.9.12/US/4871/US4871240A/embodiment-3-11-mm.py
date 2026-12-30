"""Zoom lens, 17 elements, 11.272 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.56  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (109.993, 2.66, 1.80518),  # 1
    (47.886, 9.95, 1.51633),
    (-154.805, 0.15, None),
    (44.56, 6.66, 1.60311),
    (279.089, 1.05, None),  # 5
    (375.28, 1.23, 1.7725),
    (19.204, 5.06, None),
    (-25.1, 1.1, 1.6968),
    (20.443, 3.25, 1.84666),
    (607.24, 33.85, None),  # 10
    (-187.744, 1.68, 1.4059),
    (0.0, 1.32, 1.72),
    (88.691, 1.85, None),
    (0.0, 1.0, None),
    (101.857, 2.99, 1.6968),  # 15
    (-67.647, 0.1, None),
    (36.621, 3.88, 1.6968),
    (-88.85, 1.69, None),
    (-35.061, 2.61, 1.84666),
    (-111.316, 0.1, None),  # 20
    (127.344, 4.32, 1.62299),
    (-56.488, 19.23, None),
    (13.294, 3.6, 1.509),
    (0.0, 2.49, 1.84666),
    (10.82, 2.37, None),  # 25
    (-4065.417, 2.56, 1.53172),
    (-40.622, 0.1, None),
    (12.561, 5.85, 1.64328),
    (-246.554, 3.35, None),
    (0.0, 6.0, 1.51633),  # 30
    (0.0, -0.0005361474, None),  # 31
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
