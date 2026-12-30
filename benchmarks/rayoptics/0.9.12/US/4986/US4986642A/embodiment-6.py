"""Endoscope objective, 5 elements, 1 mm, f/12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.1307, 1.883),  # 1
    (0.5594, 0.2802, None),
    (0.0, 0.8872, 1.883),
    (0.0, 0.0934, None),
    (10.8137, 0.4179, 1.60342),  # 5
    (-1.0834, 0.1167, None),
    (0.0, 0.7495, 1.51633),
    (0.0, 0.1167, None),
    (1.5069, 0.5487, 1.51633),
    (-0.9059, 0.2335, None),  # 10
    (-0.6953, 0.1494, 1.84666),
    (0.0, 0.1868, 1.883),
    (-1.7787, 0.1167, None),
    (0.0, 0.8172, 1.54869),
    (0.0, 1.802, 1.68893),  # 15
    (0.0, 0.0005, None),
    (0.0, 0.2526, 1.68893),
    (0.0, 0.0004, None),
    (0.0, 0.1167, 1.51633),
    (0.0, -0.1841236, None),  # 20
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
