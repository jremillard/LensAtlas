"""Projection lens, 13 elements, 15.5 mm, f/2.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15  # not given in the patent
EPD = 0.78  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (84.018, 2.5, 1.6968),  # 1
    (715.149, 0.2, None),
    (30.539, 1.2, 1.84666),
    (11.751, 5.41, None),
    (-938.583, 1.2, 1.62041),  # 5
    (24.27, 9.94, None),
    (206.317, 1.2, 1.7725),
    (34.447, 2.06, None),
    (184.473, 4.01, 1.80518),
    (-30.266, 0.2, None),  # 10
    (-2130.369, 1.97, 1.80518),
    (-202.442, 5.88, None),
    (-23.79, 3.41, 1.48749),
    (-17.246, 16.29, None),
    (114.738, 3.91, 1.48749),  # 15
    (-20.831, 1.0, None),
    (-19.543, 1.2, 1.697),
    (18.384, 5.19, 1.48749),
    (-47.835, 7.56, None),
    (41.868, 5.88, 1.497),  # 20
    (-28.528, 0.2, None),
    (48.42, 1.2, 1.834),
    (16.235, 7.43, 1.48749),
    (-104.619, 34.63, None),
    (0.0, 3.0, 1.48745),  # 25
    (0.0, 0.6220609, None),  # 26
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
