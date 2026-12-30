"""Endoscope objective, 4 elements, 1 mm, f/3.58. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.5574, 1.883),  # 1
    (1.4786, 0.8083, None),
    (0.0, 0.5574, 1.51633),
    (0.0, 0.0557, None),
    (0.0, 3.229, 1.883),  # 5
    (0.0, 0.0, None),
    (0.0, 0.2508, None),
    (3.4826, 1.3936, 1.72916),
    (-3.4826, 0.1394, None),
    (0.0, 0.432, 1.51401),  # 10
    (0.0, 0.1394, None),
    (2.6785, 1.2542, 1.51633),
    (-1.6389, 0.3763, 1.92286),
    (-4.6881, 0.7878, None),
    (0.0, 0.5574, 1.51633),  # 15
    (0.0, 0.0139, 1.513),
    (0.0, 0.5574, 1.5051),
    (0.0, -0.041277, None),  # 18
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
