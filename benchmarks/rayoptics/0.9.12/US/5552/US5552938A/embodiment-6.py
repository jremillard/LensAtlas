"""Projection lens, 9 elements, 75.11 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (233.984, 3.0, 1.51884),  # 1
    (48.513, 7.0, None),
    (66.115, 10.0, 1.60621),
    (-1485.5, 10.0, None),
    (0.0, 18.0, 1.51884),  # 5
    (0.0, 18.0, 1.51884),
    (0.0, 5.0, None),
    (72.835, 8.25, 1.77735),
    (-363.45, 0.2, None),
    (82.338, 7.63, 1.77735),  # 10
    (-790.3, 4.86, None),
    (-202.748, 2.0, 1.81499),
    (43.292, 13.61, None),
    (-32.656, 2.0, 1.65364),
    (1613.337, 4.3, None),  # 15
    (-70.069, 9.67, 1.77735),
    (-38.001, 0.2, None),
    (-694.527, 4.65, 1.77735),
    (-138.281, 0.2, None),
    (83.705, 10.3, 1.77735),  # 20
    (-307.197, 5.0, None),
    (0.0, 56.0, 1.51884),
    (0.0, 1.987202, None),  # 23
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
