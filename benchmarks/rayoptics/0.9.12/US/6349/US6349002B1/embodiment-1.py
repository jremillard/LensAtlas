"""Zoom lens, 7 elements, 7.2 to 13.7 mm, f/3.65 to 5.17. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.36  # no value depends on it

POSITIONS = {  # d3, d11, d15
    1: (17.49999, 1.0169, 3.339828),
    2: (11.72115, 4.75965, 3.339835),
    3: (7.7076, 9.70568, 3.339854),
}


def rows(d3, d11, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (250.7205, 2.5, 1.84666),  # 1
        (-33.0184, 1.1, 1.713),
        (11.6616, d3, None),
        (0.0, 1.8, None),
        (23.8807, 1.7, 1.72916),  # 5
        (-15.9672, 0.2, None),
        (5.6032, 3.0, 1.62588),
        (-12.0778, 1.6, 1.84666),
        (4.268, 1.1, None),
        (-9.4109, 3.3, 1.72916),  # 10
        (-8.8798, d11, None),
        (21.9677, 2.5, 1.72916),
        (-21.9677, 0.5, None),
        (0.0, 3.34, 1.5168),
        (0.0, d15, None),  # 15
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
