"""Projection lens, 9 elements, 28.1 mm, f/3.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (23.015, 1.7, 1.51454),  # 1
    (11.087, 4.0, None),
    (57.851, 4.0, 1.7725),
    (-79.932, 1.2, None),
    (-37.82, 2.0, 1.497),  # 5
    (12.676, 5.6, 1.50137),
    (-55.012, 1.3, None),
    (204.097, 4.0, 1.7495),
    (-68.864, 1.5, 1.76182),
    (82.4, 1.0, None),  # 10
    (-143.783, 3.0, 1.7945),
    (-15.036, 1.0, None),
    (-11.978, 1.5, 1.69895),
    (48.703, 0.4, None),
    (103.806, 2.8, 1.7945),  # 15
    (-15.511, 33.6381, None),  # 16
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
