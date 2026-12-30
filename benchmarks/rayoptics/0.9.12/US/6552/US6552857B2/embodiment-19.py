"""Zoom lens, 8 elements, 85 to 80.66 mm, f/2.9 to 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13, d15, d17
    1: (9.57, 13.49, 2.04, 39.009636),
    2: (9.57, 1.0, 3.64, 49.886475),
    3: (1.05, 15.98, 2.04, 39.010531),
}


def rows(d6, d13, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (43.529, 5.74, 1.618),  # 1
        (1329.322, 0.1, None),
        (57.773, 3.48, 1.618),
        (146.924, 4.07, None),
        (-152.867, 1.4, 1.7293),  # 5
        (69.999, d6, None),
        (0.0, 2.16, None),
        (-78.639, 1.03, 1.517),
        (34.758, 3.12, None),
        (-61.613, 3.83, 1.7725),  # 10
        (-43.623, 0.1, None),
        (43.469, 6.04, 1.5924),
        (-65.513, d13, None),
        (-123.985, 4.93, 1.7725),
        (-31.37, d15, None),  # 15
        (-27.441, 1.17, 1.66672),
        (804.045, d17, None),  # 17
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
