"""Wide-angle lens, 8 elements, 1 mm, f/1.24. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (4.587, 0.453, 1.7725),  # 1
    (2.509, 1.084, None),
    (12.252, 0.418, 1.7725),
    (1.859, 2.561, None),
    (-10.397, 0.418, 1.7725),  # 5
    (11.159, 1.46, 1.84666),
    (-4.77, 0.767, None),
    (0.0, 1.435, None),
    (9.783, 0.348, 1.84666),
    (2.541, 1.946, 1.51633),  # 10
    (-4.544, 0.07, None),
    (4.803, 0.348, 1.84666),
    (2.666, 1.943, 1.7725),
    (-7.399, 1.633, None),
    (0.0, 1.744, 1.51633),  # 15
    (0.0, -0.00263, None),  # 16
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
