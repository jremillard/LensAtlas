"""Telephoto lens, 15 elements, 585.79 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (286.629, 16.2, 1.48749),  # 1
    (-880.98, 65.94, None),
    (161.292, 15.8, 1.43387),
    (-824.201, 1.11, None),
    (-528.597, 4.0, 1.7495),  # 5
    (235.619, 59.99, None),
    (100.762, 13.8, 1.43387),
    (2169.151, 0.91, None),
    (72.216, 6.0, 1.51633),
    (58.679, 64.97, None),  # 10
    (684.025, 3.0, 1.92286),
    (-443.346, 2.7, 1.7495),
    (127.036, 41.45, None),
    (0.0, 4.4, None),
    (130.503, 3.76, 1.8061),  # 15
    (75.938, 6.53, 1.60311),
    (-599.947, 2.52, None),
    (70.907, 4.88, 1.84666),
    (-121.453, 2.68, 1.72916),
    (44.211, 3.54, None),  # 20
    (-102.891, 1.5, 1.804),
    (105.801, 1.98, None),
    (71.196, 2.88, 1.78472),
    (413.138, 28.03, None),
    (247.878, 5.79, 1.7495),  # 25
    (-39.66, 1.8, 1.92286),
    (-257.888, 26.16, None),
    (0.0, 2.63, 1.51633),
    (0.0, 76.420392, None),  # 29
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
