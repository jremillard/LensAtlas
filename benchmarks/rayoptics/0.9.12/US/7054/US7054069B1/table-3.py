"""US7054069B1: projector zoom with room for a prism, 23 mm, F/2.3, table 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 19
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (387.565, 8.0, 1.76166),  # 1
    (0.0, 1.0, None),
    (127.008, 5.0, 1.51872),
    (49.046, 17.0, None),
    (-245.05, 5.0, 1.51872),  # 5
    (61.215, 30.362, None),
    (-94.94, 9.0, 1.51872),
    (-61.215, 37.84, None),
    (0.0, 5.0, 1.76166),
    (94.94, 4.6, None),  # 10
    (0.0, 8.0, 1.76166),
    (-94.94, 1.0, None),
    (86.94, 6.0, 1.76166),
    (142.219, 41.24, None),
    (-52.112, 6.0, 1.51872),  # 15
    (-42.17, 1.0, None),
    (42.17, 8.0, 1.51872),
    (0.0, 2.0, None),
    (0.0, 5.1, None),
    (42.17, 4.0, 1.76166),  # 20
    (24.731, 8.0, None),
    (-20.332, 4.0, 1.76166),
    (127.008, 11.0, 1.51872),
    (-29.955, 1.0, None),
    (0.0, 7.1, 1.70042),  # 25
    (-54.003, 1.0, None),
    (98.09, 7.8, 1.70042),
    (-98.09, 44.216, None),  # 28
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
