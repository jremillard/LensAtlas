"""Projection lens, 8 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (1.987, 0.26, 1.8),  # 1
    (18.606, 0.05, None),
    (1.353, 0.17, 1.4875),
    (0.46, 0.83, None),
    (-0.377, 0.08, 1.699),  # 5
    (13.421, 0.01, None),
    (-3.419, 0.16, 1.6204),
    (-0.551, 0.01, None),
    (-2.574, 0.15, 1.6204),
    (-0.642, 0.01, None),  # 10
    (4.214, 0.14, 1.6204),
    (-2.439, 1.2, None),
    (-8.041, 0.18, 1.713),
    (-1.908, 0.01, None),
    (-48.247, 0.19, 1.713),  # 15
    (-2.051, 0.04, None),
    (0.0, 0.29, 1.5163),
    (0.0, 0.05, None),  # 18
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
