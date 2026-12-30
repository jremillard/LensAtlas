"""Telephoto lens, 16 elements, 294 mm, f/2.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (142.636, 10.36, 1.618),  # 1
    (803.414, 87.02, None),
    (64.05, 11.52, 1.43387),
    (-4275.797, 0.53, None),
    (-789.539, 1.2, 1.8061),  # 5
    (61.251, 0.25, None),
    (55.129, 9.48, 1.43387),
    (293.161, 5.47, None),
    (67.158, 3.97, 1.89286),
    (114.029, 0.15, None),  # 10
    (47.312, 1.4, 1.83481),
    (30.444, 10.09, 1.43875),
    (113.939, 5.13, None),
    (0.0, 3.69, None),
    (567.43, 1.2, 1.603),  # 15
    (43.779, 16.52, None),
    (93.335, 1.2, 1.89286),
    (58.681, 4.9, 1.497),
    (-115.284, 5.67, None),
    (80.365, 4.02, 1.85025),  # 20
    (-65.106, 1.2, 1.62299),
    (28.801, 4.48, None),
    (-49.796, 1.2, 1.7725),
    (83.318, 3.95, None),
    (94.977, 2.93, 1.69895),  # 25
    (-154.696, 5.82, None),
    (59.25, 1.2, 1.94595),
    (40.611, 6.51, 1.66565),
    (-262.154, 4.96, None),
    (0.0, 2.2, 1.51633),  # 30
    (0.0, 58.94, None),  # 31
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
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[28:-1])
print(json.dumps(out))
