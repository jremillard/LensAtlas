"""Endoscope objective, 9 elements, 1 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.5, 1.88815),  # 1
    (1.7216, 1.46, None),
    (0.0, 0.57, 1.523),
    (0.0, 0.35, None),
    (-8.5506, 0.72, 1.88815),  # 5
    (2.0726, 2.01, 1.85504),
    (0.0, 0.47, None),
    (2.0507, 0.92, 1.48915),
    (2.1645, 1.67, None),
    (0.0, 0.07, None),  # 10
    (0.0, 0.12, 2.31649),
    (0.0, 0.18, 1.51825),
    (0.0, 0.03, None),
    (3.8932, 1.15, 1.65222),
    (-1.6009, 0.33, 2.01169),  # 15
    (-8.7901, 0.03, None),
    (0.0, 0.82, 1.70442),
    (-2.9852, 0.03, None),
    (14.9972, 0.96, 1.48915),
    (-2.4888, 0.36, 1.93429),  # 20
    (-5.2167, 4.58, None),  # 21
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
