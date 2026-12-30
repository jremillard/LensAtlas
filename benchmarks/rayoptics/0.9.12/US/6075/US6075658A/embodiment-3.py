"""Photographic lens, 5 elements, 4.58 mm, f/2.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 5
EPD = 0.23  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (-31.207, 0.7, 1.71615),  # 1
    (3.5, 0.4, None),
    (12.0, 2.1, 1.83962),
    (-5.538, 1.2, None),
    (0.0, 1.7, None),  # 5
    (-30.274, 1.8, 1.83962),
    (-5.107, 0.1, None),
    (7.501, 1.0, 1.85504),
    (3.5, 0.3, None),
    (7.902, 2.3, 1.77621),  # 10
    (-16.162, 1.5, None),
    (0.0, 1.9, 1.51825),
    (0.0, 0.4052891, None),  # 13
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
