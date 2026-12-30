"""Camera lens, 7 elements, 6.035 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 0.3  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (12.502, 0.8, 1.65844),  # 1
    (7.757, 1.5, None),
    (23.343, 1.7, 1.80518),
    (-55.611, 0.2, None),
    (6.965, 0.7, 1.72),  # 5
    (3.436, 6.06, None),
    (-5.912, 1.5, 1.58913),
    (-5.127, 4.02, None),
    (100.031, 0.6, 1.84666),
    (6.788, 2.6, 1.7725),  # 10
    (-12.521, 0.2, None),
    (19.019, 1.4, 1.7859),
    (-89.125, 5.31, None),
    (0.0, 1.0, 1.52),
    (0.0, 0.0, None),  # 15
    (0.0, 3.31, 1.5488),
    (0.0, 0.2, None),
    (0.0, 0.75, 1.51633),
    (0.0, 1.365517, None),  # 19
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
