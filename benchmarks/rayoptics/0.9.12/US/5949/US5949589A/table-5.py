"""Camera lens, 10 elements, 1 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (2.234, 0.176, 1.84666),  # 1
    (1.592, 0.079, None),
    (1.808, 0.367, 1.835),
    (6.305, 0.008, None),
    (1.32, 0.122, 1.835),  # 5
    (0.668, 0.333, None),
    (3.886, 0.103, 1.835),
    (0.832, 0.378, None),
    (8.824, 0.232, 1.84666),
    (-3.208, 0.381, None),  # 10
    (-5.677, 0.594, 1.5168),
    (-1.046, 1.282, None),
    (-2.233, 0.35, 1.60311),
    (-0.666, 0.122, 1.84666),
    (-1.772, 0.209, None),  # 15
    (-2.895, 0.202, 1.7725),
    (-1.828, 0.008, None),
    (3.577, 0.303, 1.8042),
    (-4.591, 0.718, None),
    (0.0, 1.345, 1.5168),  # 20
    (0.0, 0.002747, None),  # 21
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
