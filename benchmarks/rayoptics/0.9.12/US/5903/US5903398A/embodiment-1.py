"""Zoom lens, embodiment 1, f/4 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d8, d16, d22
    1: (1.251, 20.673, 18.998, 37.496),
    2: (20.396, 13.758, 18.234, 45.175),
    3: (39.663, 1.282, 19.005, 56.88),
}


def rows(d3, d8, d16, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (82.78, 1.5, 1.80518),  # 1
        (43.938, 5.28, 1.65844),
        (-337.053, d3, None),
        (1422.876, 1.0, 1.63854),
        (19.632, 3.72, 1.80518),  # 5
        (47.092, 2.58, None),
        (-47.367, 1.0, 1.7725),
        (113.795, d8, None),
        (87.857, 3.27, 1.48749),
        (-60.0, 0.15, None),  # 10
        (47.37, 4.48, 1.5168),
        (-47.544, 1.0, 1.80518),
        (833.769, 0.15, None),
        (38.803, 2.78, 1.48749),
        (336.359, 1.5, None),  # 15
        (0.0, d16, None),
        (0.0, 12.45, None),
        (71.42, 3.69, 1.64769),
        (-33.154, 1.1, 1.63854),
        (-126.313, 2.29, None),  # 20
        (-24.186, 1.1, 1.7725),
        (-141.403, d22, None),  # 22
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
