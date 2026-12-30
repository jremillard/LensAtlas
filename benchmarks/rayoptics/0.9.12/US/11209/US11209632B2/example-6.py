"""Projection lens, 6 elements, 31.9 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (27.482, 6.4, 1.6516),  # 1
    (-193.77, 9.19, None),
    (-22.6, 0.9, 1.5927),
    (15.091, 0.87, None),
    (0.0, 1.57, None),  # 5
    (-14.806, 9.1, 1.804),
    (-18.99, 0.3, None),
    (31.0, 3.76, 1.48749),
    (-36.878, 9.46, None),
    (26.731, 1.94, 1.76182),  # 10
    (17.847, 0.44, None),
    (20.43, 6.62, 1.497),
    (-46.369, 1.48, None),
    (0.0, 20.0, 1.58913),
    (0.0, 6.0, None),  # 15
    (0.0, 1.1, 1.51823),
    (0.0, 3.95, None),
    (0.0, 0.0, None),  # 18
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
