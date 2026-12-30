"""Zoom lens, 8 elements, 36 to 68 mm, f/4.78 to 7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d16
    1: (22.093, 25.009407),
    2: (11.605, 32.637691),
    3: (3.996, 43.091384),
}


def rows(d4, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (226.548, 1.5, 1.7725),  # 1
        (19.43, 4.74, None),
        (22.868, 3.0, 1.78472),
        (37.88, d4, None),
        (0.0, 1.0, None),  # 5
        (43.097, 2.82, 1.48749),
        (-21.905, 1.5, 1.84666),
        (-32.902, 0.2, None),
        (12.276, 3.56, 1.51633),
        (-129.692, 1.58, None),  # 10
        (-33.207, 1.75, 1.834),
        (22.511, 3.01, None),
        (54.595, 4.67, 1.61293),
        (-18.841, 7.6, None),
        (-9.526, 1.5, 1.7725),  # 15
        (-23.224, d16, None),  # 16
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
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
