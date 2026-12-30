"""Telephoto lens, 16 elements, 294.17 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (127.473, 17.0, 1.43387),  # 1
    (-307.517, 10.73, None),
    (99.685, 11.3, 1.496999),
    (643.99, 5.85, None),
    (-304.401, 4.5, 1.772499),  # 5
    (121.012, 0.15, None),
    (83.253, 14.0, 1.496999),
    (-619.135, 0.15, None),
    (52.533, 5.8, 1.60342),
    (42.498, 32.7, None),  # 10
    (1185.504, 3.76, 1.846659),
    (-164.476, 0.0, None),
    (-164.476, 2.2, 1.834807),
    (98.692, 47.87, None),
    (0.0, 6.05, None),  # 15
    (70.883, 1.8, 1.846659),
    (29.52, 8.4, 1.785896),
    (-767.243, 0.95, None),
    (78.009, 4.87, 1.846659),
    (-87.548, 1.65, 1.696797),  # 20
    (33.742, 4.84, None),
    (-85.087, 1.6, 1.834807),
    (59.332, 2.16, None),
    (97.295, 8.0, 1.749497),
    (-38.518, 1.8, 1.805181),  # 25
    (-182.752, 0.15, None),
    (53.888, 5.4, 1.51633),
    (-1394.217, 10.0, None),
    (0.0, 2.0, 1.51633),
    (0.0, 53.973193, None),  # 30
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
