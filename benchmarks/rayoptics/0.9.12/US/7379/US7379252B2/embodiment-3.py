"""Endoscope objective, 5 elements, 1.2 mm, f/8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.06  # no value depends on it
DISTANCE = 9.96948  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.394, 1.883),  # 1
    (0.932, 0.19, None),
    (2.677, 0.73, 1.92286),
    (0.0, 0.05, None),
    (-1.614, 0.716, 1.7725),  # 5
    (-0.88, 0.22, None),
    (-8.207, 0.24, 1.92286),
    (3.29, 0.04, None),
    (4.507, 0.93, 1.72916),
    (-1.624, 0.5, None),  # 10
    (0.0, 1.0, 1.51633),
    (0.0, 0.842, None),
    (0.0, 0.3, 1.53113),
    (0.0, 0.054259, None),  # 14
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
