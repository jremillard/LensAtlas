"""Endoscope objective, 6 elements, 1 mm, f/3.058. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (6.0196, 0.3762, 1.883),  # 1
    (1.111, 1.5577, None),
    (2.6673, 1.1023, 1.71736),
    (-6.2168, 0.0405, None),
    (0.0, 0.1308, None),  # 5
    (5.17, 0.3762, 1.6968),
    (-1745.3945, 0.0967, None),
    (9.8513, 0.7515, 1.6968),
    (-0.7846, 0.301, 1.80518),
    (-1.2594, 0.2851, None),  # 10
    (-1.0047, 0.2591, 1.72825),
    (-1.4804, 1.003, None),
    (0.0, 0.3762, 1.51633),
    (0.0, -0.1168056, None),  # 14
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
