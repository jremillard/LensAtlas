"""Endoscope objective, 4 elements, 1 mm, f/4.68. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.7148, 1.883),  # 1
    (1.636, 1.2338, None),
    (0.0, 0.7148, 1.51633),
    (0.0, 0.0715, None),
    (0.0, 4.1406, 1.883),  # 5
    (0.0, 0.0, None),
    (0.0, 0.2616, None),
    (5.733, 0.9374, 1.7859),
    (-4.5891, 0.1072, None),
    (0.0, 1.0722, 1.521),  # 10
    (0.0, 0.143, None),
    (3.3805, 1.9484, 1.72916),
    (-1.6935, 0.5361, 1.92286),
    (-14.9347, 0.6272, None),
    (0.0, 0.6255, 1.883),  # 15
    (0.0, 0.0179, 1.513),
    (0.0, 0.7148, 1.61062),
    (0.0, -0.037769, None),  # 18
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
