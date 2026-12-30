"""Endoscope objective, 9 elements, 1.14 mm, f/6.09. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.057  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.35, 1.883),  # 1
    (1.143, 0.8, None),
    (0.0, 0.4, 1.521),
    (0.0, 0.2, None),
    (-3.168, 1.7, 1.58144),  # 5
    (-2.275, 0.3, None),
    (5.612, 0.8, 1.51742),
    (-1.347, 0.3, 1.92286),
    (-2.088, 0.1, None),
    (0.0, 0.03, None),  # 10
    (0.0, 0.26, None),
    (0.0, 0.3, 1.7725),
    (1.355, 0.55, 1.72825),
    (3.429, 0.1, None),
    (0.0, 1.7, None),  # 15
    (4.388, 1.2, 1.816),
    (-5.888, 0.01, None),
    (4.441, 1.53, 1.603),
    (-2.32, 0.3, 1.92286),
    (11.964, 0.13, None),  # 20
    (0.0, 0.4, 1.523),
    (0.0, 0.8, None),
    (0.0, 0.75, 1.51633),
    (0.0, 0.01, 1.513),
    (0.0, 0.65, 1.5051),  # 25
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
