"""Projection lens, 14 elements, 28.8 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (66.332, 10.816, 1.651597),  # 1
    (496.073, 0.2, None),
    (115.551, 5.092, 1.496999),
    (33.232, 12.819, None),
    (-371.754, 3.018, 1.496999),  # 5
    (41.485, 7.978, None),
    (-94.879, 2.477, 1.496999),
    (49.847, 6.788, None),
    (-109.702, 5.556, 1.651597),
    (-42.704, 37.314, None),  # 10
    (34.776, 7.252, 1.48749),
    (-45.757, 0.21, None),
    (0.0, 4.111, None),
    (-29.032, 1.556, 1.518229),
    (31.2, 1.889, None),  # 15
    (30.047, 6.601, 1.48749),
    (-29.031, 5.907, None),
    (-22.825, 1.538, 1.518229),
    (36.027, 2.291, None),
    (39.665, 7.146, 1.496999),  # 20
    (-34.38, 2.494, None),
    (272.445, 4.498, 1.496999),
    (-38.27, 4.579, None),
    (-26.617, 1.921, 1.518229),
    (33.968, 3.405, None),  # 25
    (47.573, 6.586, 1.496999),
    (-49.138, 8.553, None),
    (53.125, 4.764, 1.496999),
    (-231.356, 7.66, None),
    (0.0, 30.0, 1.5168),  # 30
    (0.0, 3.0, None),
    (0.0, 3.0, 1.50847),
    (0.0, 1.7289, None),  # 33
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
