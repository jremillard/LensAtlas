"""Projection lens, 11 elements, 58.862 mm, f/4.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (93.256, 2.0, 1.70557),  # 1
    (49.921, 16.5, None),
    (-1601.424, 6.8, 1.76168),
    (-129.048, 0.3, None),
    (71.798, 2.0, 1.7469),  # 5
    (36.504, 35.69, None),
    (-38.887, 2.0, 1.7469),
    (-63.978, 0.3, None),
    (334.693, 9.75, 1.51977),
    (-46.609, 0.54, None),  # 10
    (107.775, 2.0, 1.6966),
    (22.829, 8.0, 1.60718),
    (57.573, 68.35, None),
    (-147.456, 2.0, 1.79192),
    (335.277, 8.5, 1.51825),  # 15
    (-66.175, 0.32, None),
    (-301.023, 7.0, 1.48915),
    (-91.04, 0.21, None),
    (2681.391, 8.5, 1.48915),
    (-102.594, 169.494893, None),  # 20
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
