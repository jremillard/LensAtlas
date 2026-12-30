"""Photographic lens, 8 elements, 13.3 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.66  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (51.05, 3.7, 1.80518),  # 1
    (-160.26, 0.15, None),
    (39.93, 1.9, 1.83481),
    (13.16, 10.42, None),
    (-11.98, 3.35, 1.51633),  # 5
    (-22.12, 20.44, None),
    (0.0, 2.7, None),
    (218.31, 4.4, 1.7725),
    (-64.56, 0.15, None),
    (20.95, 4.3, 1.60311),  # 10
    (112.98, 1.8, None),
    (146.79, 1.7, 1.84666),
    (18.86, 4.22, None),
    (57.42, 3.5, 1.60311),
    (-45.66, 0.15, None),  # 15
    (21.37, 3.7, 1.60311),
    (370.34, 14.0, None),
    (0.0, 5.4, 1.51633),
    (0.0, 6.150011, None),  # 19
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
