"""Zoom lens, 12 elements, 50.18 to 193.99 mm, f/4.5 to 6.18. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d21
    1: (1.6, 22.0, 38.481468),
    2: (32.7, 7.0, 52.273385),
    3: (37.9, 0.5, 62.677116),
}


def rows(d5, d10, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (150.4, 1.0, 1.834),  # 1
        (57.65, 6.3, 1.497),
        (-88.0, 0.1, None),
        (46.35, 2.9, 1.4875),
        (92.7, d5, None),  # 5
        (-4016.78, 1.0, 1.4875),
        (29.09, 3.5, None),
        (-26.18, 1.0, 1.6204),
        (24.23, 2.9, 1.7552),
        (149.49, d10, None),  # 10
        (0.0, 1.5, None),
        (48.83, 3.0, 1.6204),
        (-63.62, 0.1, None),
        (31.49, 4.2, 1.5638),
        (-35.71, 1.0, 1.7552),  # 15
        (164.88, 24.9, None),
        (40.25, 1.0, 1.744),
        (14.07, 3.8, 1.575),
        (-60.17, 1.6, None),
        (-24.08, 1.5, 1.6779),  # 20
        (-164.62, d21, None),  # 21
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
