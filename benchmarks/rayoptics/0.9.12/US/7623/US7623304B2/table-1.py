"""Projection lens, 13 elements, 15.93 mm, f/2.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15  # not given in the patent
EPD = 0.8  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (23.316, 1.2, 1.84666),  # 1
    (13.619, 5.54, None),
    (135.368, 3.58, 1.68893),
    (-50.772, 0.2, None),
    (320.245, 1.2, 1.8042),  # 5
    (16.495, 2.68, None),
    (250.281, 1.2, 1.834),
    (30.699, 6.86, None),
    (362.91, 3.71, 1.63854),
    (-34.26, 2.68, None),  # 10
    (-17.44, 3.65, 1.48749),
    (-15.159, 8.5, None),
    (50.374, 3.3, 1.84666),
    (-629.486, 17.53, None),
    (-41.231, 3.2, 1.834),  # 15
    (33.695, 0.79, None),
    (73.862, 3.79, 1.48749),
    (-28.852, 7.22, None),
    (38.041, 5.7, 1.497),
    (-32.767, 0.2, None),  # 20
    (46.641, 1.2, 1.8061),
    (16.594, 7.02, 1.48749),
    (-105.802, 34.0, None),
    (-100.0, 3.0, 1.7725),
    (-44.0, 0.63, None),  # 25
    (0.0, 3.0, 1.48745),
    (0.0, 0.6325289, None),  # 27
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
