"""Camera lens, 7 elements, 16 mm, f/1.42. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.8  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (22.067, 3.09, 1.71299),  # 1
    (608.813, 0.3, None),
    (11.324, 2.9, 1.48749),
    (6.283, 3.49, None),
    (0.0, 1.87, None),  # 5
    (0.0, 2.13, None),
    (-7.012, 2.99, 1.72825),
    (39.275, 3.82, 1.71299),
    (-11.486, 0.3, None),
    (69.755, 2.43, 1.8061),  # 10
    (-22.568, 0.3, None),
    (21.372, 3.44, 1.84666),
    (11.212, 1.3, None),
    (13.24, 3.29, 1.71299),
    (-239.367, 9.73, None),  # 15
    (0.0, 0.75, 1.51633),
    (0.0, 0.49846, None),  # 17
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
