"""Endoscope objective, 5 elements, f/4.373. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.08  # no value depends on it
DISTANCE = 33.1  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.2423, 1.6779),  # 1
    (1.0785, 0.2441, None),
    (2.555, 0.6571, 1.883),
    (0.0, 0.03, None),
    (0.0, 0.3, 1.52134),  # 5
    (0.0, 0.12, None),
    (-2.9744, 0.8365, 1.883),
    (-1.4487, 0.08, None),
    (4.3909, 1.4599, 1.72916),
    (-1.7213, 0.2457, 1.92286),  # 10
    (-6.9271, 0.8544, None),
    (0.0, 0.5, 1.51633),
    (0.0, 0.02, 1.51),
    (0.0, 0.7, 1.61062),
    (0.0, 0.0262, None),  # 15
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
