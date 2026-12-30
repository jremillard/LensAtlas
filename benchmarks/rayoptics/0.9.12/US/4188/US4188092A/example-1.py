"""Camera lens, 11 elements, 1 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (3.4178, 0.1346, 1.58913),  # 1
    (14.7626, 0.0082, None),
    (1.2691, 0.0612, 1.68893),
    (0.5642, 0.1892, None),
    (1.3099, 0.0979, 1.59551),  # 5
    (2.8093, 0.0938, None),
    (2.6138, 0.0408, 1.58913),
    (0.5419, 0.1744, None),
    (1.8876, 0.1306, 1.80518),
    (-2.9555, 0.5203, 1.62041),  # 10
    (-6.9175, 0.0816, None),
    (19.2176, 0.1714, 1.804),
    (-0.9078, 0.1212, None),
    (-1.1481, 0.0857, 1.6968),
    (-0.7869, 0.0408, 1.80518),  # 15
    (2.096, 0.0551, None),
    (-4.841, 0.1265, 1.6968),
    (-0.9381, 0.0061, None),
    (11.8518, 0.1102, 1.7725),
    (-2.0774, 1.502224, None),  # 20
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
