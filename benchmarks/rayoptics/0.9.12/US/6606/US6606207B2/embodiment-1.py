"""Reproduction lens, 6 elements, 37.87 mm, f/5.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (14.178, 4.19, 1.6968),  # 1
    (20.342, 0.68, None),
    (-32.098, 2.24, 1.76182),
    (151.664, 0.28, None),
    (0.0, 1.0, None),  # 5
    (23.004, 6.2, 1.7725),
    (-19.472, 0.52, None),
    (-11.661, 4.13, 1.74077),
    (-13.398, 5.13, None),
    (-11.155, 1.49, 1.62588),  # 10
    (-16.705, 1.29, None),
    (-10.82, 1.79, 1.60342),
    (-19.652, 2.3, None),
    (0.0, 0.7, 1.51633),
    (0.0, 1.3, None),  # 15
    (0.0, 0.7, 1.51633),
    (0.0, 18.630265, None),  # 17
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
