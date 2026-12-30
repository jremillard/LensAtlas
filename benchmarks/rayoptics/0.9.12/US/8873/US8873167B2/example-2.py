"""Wide-angle camera lens without ghost images, f/2, example 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.081  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (13.545, 1.0, 1.804),  # 1
    (4.939, 3.38, None),
    (0.0, 0.8, 1.773),
    (3.839, 7.74, None),
    (8.621, 1.36, 1.847),  # 5
    (0.0, 1.6, None),
    (0.0, 1.51, None),
    (21.189, 2.55, 1.618),
    (-3.006, 0.5, 1.923),
    (-8.007, 0.1, None),  # 10
    (10.76, 1.5, 1.618),
    (-11.633, 2.32, None),
    (0.0, 0.7, 1.517),
    (0.0, 2.3, None),
    (0.0, 0.4, 1.517),  # 15
    (0.0, 0.13, None),  # 16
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
