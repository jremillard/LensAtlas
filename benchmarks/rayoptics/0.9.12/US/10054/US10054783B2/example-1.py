"""Endoscope objective with a variable direction of view, 5 elements, 1 mm, f/4.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.415, 1.883),  # 1
    (0.0, 0.415, 1.883),
    (0.0, 0.05, None),
    (0.0, 0.277, 1.883),
    (0.0, 0.277, 1.883),  # 5
    (0.0, 0.025, None),
    (0.0, 0.025, None),
    (0.0, 0.277, 1.883),
    (0.0, 0.277, 1.883),
    (0.0, 0.116, None),  # 10
    (-0.652, 0.126, 1.518),
    (0.0, 0.277, 1.883),
    (-0.983, 0.015, None),
    (3.984, 0.252, 1.883),
    (-3.162, 0.015, None),  # 15
    (1.166, 0.352, 1.693),
    (-2.585, 0.126, 1.959),
    (1.622, 0.338, None),
    (0.0, 0.252, 1.516),
    (0.0, 0.352, 1.614),  # 20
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
