"""Endoscope objective, 11 elements, 1.1 mm, f/11.01. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 0.055  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.2701, 1.883),  # 1
    (0.552, 0.3339, None),
    (0.0, 0.2161, 1.52287),
    (0.0, 0.0982, None),
    (1.8909, 0.2701, 1.883),  # 5
    (0.0, 0.0124, 1.524),
    (-5.4025, 0.1351, 1.56384),
    (5.4025, 0.0124, 1.524),
    (0.0, 0.054, 1.74),
    (0.0, 0.0, None),  # 10
    (0.0, 0.054, 1.74),
    (0.0, 0.0124, 1.524),
    (-5.4025, 0.1351, 1.56384),
    (5.4025, 0.0124, 1.524),
    (0.0, 0.4118, 1.883),  # 15
    (-1.2651, 0.073, None),
    (0.0, 0.2161, 1.52287),
    (0.0, 0.0162, None),
    (0.0, 0.335, 1.51399),
    (0.0, 0.223, None),  # 20
    (7.9626, 0.7982, 1.755),
    (-0.774, 0.242, 1.84666),
    (0.0, 0.6194, None),
    (0.0, 0.0, None),
    (0.0, 0.5402, 1.51633),  # 25
    (0.0, 0.6753, 1.52287),
    (0.0, -0.021115, None),  # 27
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
