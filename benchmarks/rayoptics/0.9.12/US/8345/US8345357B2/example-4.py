"""Projection lens, 15 elements, 17.1 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 0.87  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (69.577, 3.2, 1.6968),  # 1
    (35.806, 12.599, None),
    (157.415, 2.6, 1.6968),
    (52.294, 23.11, None),
    (251.239, 8.088, 1.7859),  # 5
    (-75.779, 0.7, None),
    (155.204, 2.2, 1.58913),
    (35.478, 13.511, None),
    (-76.268, 4.0, 1.58913),
    (73.145, 8.925, None),  # 10
    (50.075, 14.0, 1.5168),
    (-30.345, 0.01, None),
    (-30.345, 3.344, 1.7552),
    (-42.752, 18.364, None),
    (-37.558, 2.493, 1.497),  # 15
    (37.787, 5.671, None),
    (56.897, 6.034, 1.62004),
    (-83.594, 31.155, None),
    (0.0, 30.375, None),
    (745.999, 6.874, 1.48749),  # 20
    (-35.966, 3.772, None),
    (-30.668, 2.007, 1.8061),
    (-275.287, 0.578, None),
    (73.062, 8.393, 1.45847),
    (-48.29, 0.5, None),  # 25
    (198.979, 2.0, 1.7859),
    (47.507, 5.55, None),
    (97.178, 6.296, 1.497),
    (-82.6, 0.3, None),
    (69.063, 6.381, 1.497),  # 30
    (-127.704, 9.3, None),
    (0.0, 70.0, 1.5168),
    (0.0, 3.0, None),
    (0.0, 3.0, 1.50847),
    (0.0, 3.7987, None),  # 35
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
