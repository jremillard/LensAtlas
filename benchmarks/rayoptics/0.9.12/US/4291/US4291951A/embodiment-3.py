"""Photographic lens, 10 elements, 100 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (247.45, 20.65, 1.65844),  # 1
    (845.82, 0.41, None),
    (126.3, 5.71, 1.68893),
    (48.283, 16.18, None),
    (135.01, 11.8, 1.68893),  # 5
    (-2725.7, 4.92, None),
    (-717.11, 3.67, 1.7725),
    (53.367, 9.91, None),
    (94.059, 58.05, 1.69895),
    (-188.72, 8.99, None),  # 10
    (878.83, 3.67, 1.61484),
    (123.89, 14.23, 1.7725),
    (-87.013, 4.59, None),
    (-88.33, 4.08, 1.80518),
    (153.87, 3.84, None),  # 15
    (-352.69, 14.16, 1.6968),
    (-79.84, 0.41, None),
    (-502.32, 13.68, 1.6968),
    (-130.1, 154.5, None),  # 19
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
