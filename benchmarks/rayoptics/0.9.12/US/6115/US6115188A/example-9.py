"""Telephoto lens, 15 elements, 392.64 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (167.587, 27.0, 1.43387),  # 1
    (-346.205, 1.87, None),
    (163.356, 16.0, 1.496999),
    (25425.58, 4.96, None),
    (-447.338, 6.0, 1.834807),  # 5
    (267.426, 21.31, None),
    (103.158, 17.0, 1.496999),
    (683.915, 0.15, None),
    (75.382, 8.0, 1.51633),
    (55.902, 39.39, None),  # 10
    (1931.153, 5.0, 1.846659),
    (-225.124, 3.3, 1.772499),
    (109.389, 85.72, None),
    (0.0, 3.0, None),
    (88.332, 2.0, 1.846658),  # 15
    (39.146, 8.5, 1.772499),
    (-739.093, 1.5, None),
    (62.058, 6.0, 1.846659),
    (-399.632, 2.0, 1.712995),
    (33.551, 7.0, None),  # 20
    (-115.612, 2.0, 1.834807),
    (71.877, 4.9, None),
    (73.591, 6.0, 1.712995),
    (628.875, 5.0, None),
    (61.246, 9.0, 1.51633),  # 25
    (-74.111, 2.5, 1.834),
    (-242.883, 10.0, None),
    (0.0, 10.0, None),
    (0.0, 2.0, 1.51633),
    (0.0, 46.113878, None),  # 30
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
