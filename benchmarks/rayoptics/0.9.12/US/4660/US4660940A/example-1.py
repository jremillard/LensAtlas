"""Camera lens, 8 elements, 100 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (5781.808, 7.92, 1.51633),  # 1
    (-544.629, 0.354, None),
    (161.965, 4.425, 1.7495),
    (46.863, 22.675, None),
    (-128.013, 3.54, 1.51633),  # 5
    (71.544, 10.776, None),
    (478.029, 12.394, 1.7495),
    (-186.159, 0.531, None),
    (71.24, 20.473, 1.6779),
    (-198.374, 34.557, None),  # 10
    (144.315, 16.298, 1.6968),
    (-33.911, 3.614, 1.834),
    (86.158, 4.571, None),
    (1392.204, 5.931, 1.6968),
    (-67.681, 131.508786, None),  # 15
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
