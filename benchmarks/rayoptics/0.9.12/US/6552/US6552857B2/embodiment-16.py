"""Lens with several focus positions, 8 elements, 85.29 to 84.98 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13, d15, d17
    1: (7.67, 16.69, 1.91, 39.006957),
    2: (7.67, 4.3, 3.57, 49.727561),
    3: (1.53, 16.69, 1.91, 39.016473),
}


def rows(d6, d13, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (61.471, 6.85, 1.5924),  # 1
        (-199.032, 0.64, None),
        (45.274, 5.0, 1.497),
        (74.061, 6.26, None),
        (-54.503, 2.2, 1.62588),  # 5
        (60.762, d6, None),
        (0.0, 1.57, None),
        (-391.546, 1.0, 1.53172),
        (69.575, 3.11, None),
        (-43.41, 2.92, 1.7725),  # 10
        (-32.903, 0.1, None),
        (52.896, 4.63, 1.5924),
        (-71.126, d13, None),
        (-129.102, 4.22, 1.7725),
        (-31.271, d15, None),  # 15
        (-27.022, 1.7, 1.67003),
        (619.349, d17, None),  # 17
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
