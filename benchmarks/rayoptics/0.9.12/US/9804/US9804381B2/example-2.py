"""Oblique-viewing endoscope objective, 4 elements, 0.6148 mm, f/6.104. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.031  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.2955, 1.88815),  # 1
    (0.7592, 0.2907, None),
    (0.0, 2.2481, 1.88815),
    (0.0, 0.2229, None),
    (0.0, 0.0969, None),  # 5
    (39.5292, 0.4464, 1.77621),
    (-1.0693, 0.2958, None),
    (0.0, 0.2907, 1.523),
    (0.0, 0.3147, None),
    (2.7791, 0.6343, 1.73234),  # 10
    (-1.4607, 0.3018, 1.97189),
    (18.6587, 0.4059, None),
    (0.0, 0.3198, 1.51825),
    (0.0, 0.0097, 1.515),
    (0.0, 0.3876, 1.507),  # 15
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
