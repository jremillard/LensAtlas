"""Eyepiece, 6 elements, 25 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (-133.79, 3.74, 1.834),  # 1
    (-36.0, 9.5, None),
    (-15.36, 1.8, 1.64769),
    (-710.79, 0.63, None),
    (-138.23, 7.51, 1.7725),  # 5
    (-20.83, 0.2, None),
    (45.44, 4.55, 1.7725),
    (-295.68, 0.2, None),
    (18.13, 1.5, 1.84666),
    (10.8, 5.4, 1.713),  # 10
    (18.92, 15.0, None),
    (0.0, 0.0, None),  # 12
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
