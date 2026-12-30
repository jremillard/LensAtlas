"""Reproduction lens, 6 elements, 38.81 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (14.157, 3.64, 1.6968),  # 1
    (18.619, 0.75, None),
    (-29.043, 1.6, 1.76182),
    (379.622, 0.26, None),
    (0.0, 1.0, None),  # 5
    (22.934, 6.27, 1.7725),
    (-20.175, 0.54, None),
    (-11.718, 3.82, 1.74077),
    (-13.902, 6.88, None),
    (-10.644, 1.36, 1.62588),  # 10
    (-15.572, 1.02, None),
    (-11.125, 1.8, 1.60342),
    (-17.734, 2.3, None),
    (0.0, 1.0, 1.51633),
    (0.0, 1.3, None),  # 15
    (0.0, 0.7, 1.51633),
    (0.0, 19.067335, None),  # 17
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
