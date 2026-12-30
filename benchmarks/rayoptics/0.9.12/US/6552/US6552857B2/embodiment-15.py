"""Zoom lens, 8 elements, 123.31 to 119.04 mm, f/2.9 to 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13, d15, d17
    1: (19.83, 20.5, 2.74, 59.118991),
    2: (19.83, 3.61, 5.04, 73.726776),
    3: (11.83, 23.39, 2.74, 59.106224),
}


def rows(d6, d13, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (83.484, 7.7, 1.618),  # 1
        (-1080.03, 0.1, None),
        (59.633, 5.78, 1.618),
        (132.321, 1.84, None),
        (1123.68, 2.04, 1.6398),  # 5
        (67.0, d6, None),
        (0.0, 4.87, None),
        (-44.744, 1.5, 1.54072),
        (72.0, 4.37, None),
        (-72.95, 2.82, 1.7725),  # 10
        (-49.229, 0.1, None),
        (75.0, 7.98, 1.5924),
        (-60.0, d13, None),
        (-144.0, 5.46, 1.7725),
        (-43.709, d15, None),  # 15
        (-37.98, 1.7, 1.66672),
        (-1020.662, d17, None),  # 17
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
