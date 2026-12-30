"""Lens for inspection cameras, 35 mm f/2, example 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (41.437, 4.5, 1.59522),  # 1
    (-74.27, 0.3, None),
    (14.109, 2.38, 1.8515),
    (24.543, 0.93, None),
    (20.318, 1.2, 1.57501),  # 5
    (9.032, 3.36, None),
    (0.0, 3.14, None),
    (-14.368, 4.5, 1.71736),
    (19.85, 5.81, 1.713),
    (-19.332, 0.3, None),  # 10
    (30.332, 2.19, 1.83481),
    (-140.123, 2.0, None),
    (55.096, 1.2, 1.71736),
    (10.299, 3.81, None),
    (-11.409, 3.22, 1.56384),  # 15
    (-19.411, 0.3, None),
    (28.933, 3.86, 1.8515),
    (-29.19, 11.89, None),
    (0.0, 0.75, 1.51633),
    (0.0, 1.004313, None),  # 20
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
out["f1"] = None  # this program cannot calculate it
print(json.dumps(out))
