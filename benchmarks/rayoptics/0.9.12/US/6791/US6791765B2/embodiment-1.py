"""Camera lens, 17 elements, 5.1 mm, f/1.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 0.26  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (50.806, 2.0, 1.74319),  # 1
    (23.515, 7.32, None),
    (50.506, 1.9, 1.804),
    (22.567, 7.0, None),
    (133.395, 1.8, 1.72915),  # 5
    (34.394, 5.72, None),
    (155.694, 10.38, 1.497),
    (-31.152, 7.0, None),
    (-3948.57, 6.44, 1.48749),
    (-28.97, 0.2, None),  # 10
    (-897.003, 1.7, 1.88299),
    (29.996, 4.41, None),
    (94.999, 4.0, 1.80517),
    (-25.28, 2.0, 1.7725),
    (41.209, 31.5, None),  # 15
    (87.191, 2.0, 1.72915),
    (10.999, 5.24, 1.64769),
    (-82.613, 5.4, None),
    (0.0, 6.0, None),
    (-20.282, 3.0, 1.816),  # 20
    (-164.376, 0.2, None),
    (42.223, 6.11, 1.51633),
    (-30.711, 8.0, None),
    (-424.839, 1.3, 1.88299),
    (33.33, 7.08, 1.497),  # 25
    (-28.278, 1.0, None),
    (96.119, 1.3, 1.88299),
    (22.607, 5.71, 1.48749),
    (-63.887, 0.12, None),
    (27.654, 4.89, 1.48749),  # 30
    (-65.16, 0.0, None),
    (0.0, 33.0, 1.60859),
    (0.0, 13.2, 1.5168),
    (0.0, 9.62, None),  # 34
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
# From surface 31, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[30:-1])
print(json.dumps(out))
