"""Projection lens, 15 elements, 17.1 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 0.86  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (73.292, 3.2, 1.6968),  # 1
    (36.999, 11.98, None),
    (154.035, 2.6, 1.6968),
    (48.822, 28.462, None),
    (694.482, 7.023, 1.7859),  # 5
    (-68.468, 0.746, None),
    (199.069, 2.2, 1.58913),
    (38.594, 16.82, None),
    (-108.823, 2.0, 1.58913),
    (71.716, 7.968, None),  # 10
    (48.39, 14.0, 1.5168),
    (-31.239, 0.01, None),
    (-31.239, 3.0, 1.7552),
    (-43.267, 16.081, None),
    (-34.95, 2.496, 1.497),  # 15
    (40.744, 3.805, None),
    (55.002, 5.993, 1.62004),
    (-91.034, 32.163, None),
    (0.0, 31.325, None),
    (-6287.043, 5.95, 1.45847),  # 20
    (-36.537, 3.816, None),
    (-30.792, 2.011, 1.8061),
    (-199.818, 0.526, None),
    (82.433, 7.961, 1.497),
    (-49.467, 0.5, None),  # 25
    (134.001, 2.0, 1.7859),
    (46.71, 5.777, None),
    (99.55, 6.168, 1.497),
    (-85.822, 0.3, None),
    (72.374, 6.149, 1.497),  # 30
    (-135.245, 9.3, None),
    (0.0, 70.0, 1.5168),
    (0.0, 3.0, None),
    (0.0, 3.0, 1.50847),
    (0.0, 2.6458, None),  # 35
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
