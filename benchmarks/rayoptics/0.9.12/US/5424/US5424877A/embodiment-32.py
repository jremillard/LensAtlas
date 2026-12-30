"""Endoscope objective, 7 elements, 1 mm, f/6.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.2283, 1.7682),  # 1
    (3.0167, 0.2192, None),
    (0.0, 0.1826, 1.788),
    (0.6201, 0.274, None),
    (0.0, 3.0587, 1.788),  # 5
    (0.0, 1.3915, 1.788),
    (-1.8673, 0.1651, None),
    (2.4066, 1.3699, 1.62041),
    (-1.2264, 0.4566, 1.78472),
    (1.8035, 1.065, None),  # 10
    (4.6779, 2.0695, 1.6727),
    (0.0, 1.0406, 1.713),
    (-3.7547, 1.80996, None),  # 13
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
