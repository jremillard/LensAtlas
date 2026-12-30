"""Lithography lens, 1:1, 100 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (164.85, 4.22, 1.50526),  # 1
    (431.24, 0.12, None),
    (58.5, 4.22, 1.50526),
    (431.24, 0.12, None),
    (30.22, 2.41, 1.56508),  # 5
    (19.9, 12.67, 1.57899),
    (105.55, 1.8, 1.54221),
    (19.66, 28.0, None),
    (-19.66, 1.8, 1.54221),
    (-105.55, 12.67, 1.57899),  # 10
    (-19.9, 2.41, 1.56508),
    (-30.22, 0.12, None),
    (-431.24, 4.22, 1.50526),
    (-58.5, 0.12, None),
    (-431.24, 4.22, 1.50526),  # 15
    (-165.85, 137.188, None),  # 16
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
