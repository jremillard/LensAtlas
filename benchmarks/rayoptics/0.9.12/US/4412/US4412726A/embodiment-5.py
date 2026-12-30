"""Fisheye lens, 9 elements, 1 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (4.3046, 0.1299, 1.713),  # 1
    (0.8034, 0.5688, None),
    (1.5151, 0.0938, 1.618),
    (0.839, 0.3313, None),
    (7.0679, 0.125, 1.805),  # 5
    (0.0, 0.0063, None),
    (2.0927, 0.4838, 1.5927),
    (-1.578, 0.1875, 1.6),
    (7.3459, 0.0806, None),
    (0.0, 0.0938, 1.581),  # 10
    (0.0, 0.25, None),
    (-4.7523, 0.05, 1.58144),
    (1.2959, 0.25, 1.65844),
    (-1.1273, 0.0063, None),
    (3.2103, 0.3125, 1.48749),  # 15
    (-0.8604, 0.0913, 1.80518),
    (-2.2499, 2.203647, None),  # 17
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
