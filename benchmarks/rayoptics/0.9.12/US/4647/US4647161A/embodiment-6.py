"""Fisheye lens, 6 elements, 15.524 mm, f/1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.78  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (39.69, 1.5, 1.744),  # 1
    (17.5, 13.44, None),
    (97.0, 1.4, 1.6583),
    (14.0, 16.6, None),
    (0.0, 1.0, 1.54),  # 5
    (0.0, 1.0, None),
    (16.75, 3.4, 1.68134),
    (90.0, 11.53, None),
    (49.3, 3.6, 1.48656),
    (-8.75, 0.65, 1.7847),  # 10
    (-24.2, 0.1, None),
    (-34.2, 1.2, 1.80741),
    (-22.5, 37.182219, None),  # 13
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
