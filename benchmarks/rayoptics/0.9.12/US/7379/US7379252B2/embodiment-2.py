"""Endoscope objective, 5 elements, 1.2 mm, f/8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.06  # no value depends on it
DISTANCE = 9.98549  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.402, 1.883),  # 1
    (0.748, 0.18, None),
    (2.265, 0.64, 1.92286),
    (0.0, 0.063, None),
    (-3.107, 0.745, 1.7725),  # 5
    (-0.856, 0.3, None),
    (-8.485, 0.25, 1.92286),
    (2.631, 0.073, None),
    (4.662, 1.06, 1.7725),
    (-1.862, 1.123, None),  # 10
    (0.0, 0.5, 1.51633),
    (0.0, 0.3, None),
    (0.0, 0.3, 1.53113),
    (0.0, 0.048374, None),  # 14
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
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
