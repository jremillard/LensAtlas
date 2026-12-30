"""Camera lens with exchangeable component, 9 elements, 58.5 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (30.446, 1.3, 1.80518),  # 1
    (19.238, 2.97, 1.60311),
    (33.002, 0.15, None),
    (15.577, 3.85, 1.6968),
    (41.822, 11.68, None),  # 5
    (-38.856, 2.0, 1.54869),
    (-9.395, 0.8, 1.6968),
    (31.732, 1.0, None),
    (38.382, 1.3, 1.5927),
    (15.718, 3.29, 1.7725),  # 10
    (-51.995, 6.25, None),
    (-9.8177, 1.7, 1.59551),
    (-13.56, 0.15, None),
    (178.137, 3.0, 1.6968),
    (-289.663, 18.6645, None),  # 15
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
