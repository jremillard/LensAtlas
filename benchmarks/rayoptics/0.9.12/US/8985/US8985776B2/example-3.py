"""Projection lens, 6 elements, 17.29 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.86  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (9.1, 6.81, 1.84666),  # 1
    (4.23, 2.413, None),
    (11.06, 4.55, 1.6935),
    (-4.77, 0.54, 1.5927),
    (9.67, 2.38, None),  # 5
    (-9.7, 1.81, 1.6516),
    (-8.26, 0.1, None),
    (54.79, 3.79, 1.618),
    (-10.34, 0.5, None),
    (0.0, 0.7, 1.51007),  # 10
    (0.0, 12.41, None),
    (20.89, 1.6, 1.84666),
    (48.92, 0.8, None),
    (0.0, 0.62, 1.51007),
    (0.0, 0.0, None),  # 15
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
