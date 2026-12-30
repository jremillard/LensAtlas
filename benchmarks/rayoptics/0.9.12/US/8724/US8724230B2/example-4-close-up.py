"""Endoscope objective, 5 elements, 0.975 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.049  # no value depends on it
DISTANCE = 2.927  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.223, 1.768),  # 1
    (0.831, 0.404, None),
    (-1.873, 0.264, 1.883),
    (-1.845, 0.039, None),
    (0.0, 0.023, None),  # 5
    (0.0, 0.33, None),
    (0.0, 0.701, 1.883),
    (-1.125, 0.046, None),
    (3.066, 0.752, 1.518),
    (-0.894, 0.231, 1.923),  # 10
    (-3.185, 0.739, None),
    (0.0, 0.239, 1.523),
    (0.0, 0.023, None),
    (0.0, 0.239, 1.51),
    (0.0, 0.039, None),  # 15
    (0.0, 0.385, 1.516),
    (0.0, 0.015, 1.51),
    (0.0, 0.501, 1.506),
    (0.0, 0.0, None),  # 19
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
