"""Fisheye lens with relay, 12 elements, 1.35 mm, f/2.27. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.068  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (5.805, 1.0, 1.883),  # 1
    (2.908, 2.5, None),
    (9.004, 0.9, 1.7725),
    (1.89, 1.0, None),
    (4.002, 1.2, 1.72825),  # 5
    (6.991, 1.5, None),
    (0.0, 1.5, None),
    (-4.021, 0.9, 1.7725),
    (-2.28, 0.2, None),
    (3.771, 1.4, 1.72916),  # 10
    (-2.132, 1.4, 1.69895),
    (29.857, 2.25, None),
    (0.0, 2.25, None),
    (-8.175, 1.55, 1.69895),
    (-4.16, 3.5, None),  # 15
    (13.083, 1.7, 1.58913),
    (-34.244, 5.5, None),
    (0.0, 5.0, None),
    (-171.745, 1.4, 1.78472),
    (4.966, 1.6, 1.72916),  # 20
    (8.754, 1.0, None),
    (49.792, 1.4, 1.72916),
    (-10.237, 0.02, None),
    (7.151, 1.7, 1.58913),
    (-78.839, 3.2, None),  # 25
    (0.0, 3.5, 1.51633),
    (0.0, 3.5, 1.51633),
    (0.0, 2.5, None),
    (0.0, 3.0, 1.51633),
    (0.0, 1.1578, None),  # 30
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
out["bf"] = focus(lens)
print(json.dumps(out))
