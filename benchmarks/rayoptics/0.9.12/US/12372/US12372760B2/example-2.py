"""Zoom projection lens, 23 elements, 13.111 to 19.12 mm, f/2.35 to 2.49. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 33
EPD = 0.66  # no value depends on it

POSITIONS = {  # d14, d22, d26, d32, d45
    1: (28.411, 22.016, 4.675, 32.987, 6.0),
    2: (29.84, 9.889, 15.373, 22.456, 16.532),
    3: (26.476, 3.653, 24.973, 13.668, 25.319),
}


def rows(d14, d22, d26, d32, d45):
    """Surfaces 1 to 51: radius (0 is flat), thickness, index."""
    return [
        (107.21, 6.5, 1.62299),  # 1
        (62.359, 15.75, None),
        (95.185, 5.2, 1.72916),
        (51.122, 23.976, None),
        (222.503, 4.3, 1.59282),  # 5
        (65.774, 15.616, None),
        (266.825, 15.299, 1.58144),
        (-97.746, 6.3, None),
        (184.501, 3.9, 1.6727),
        (60.532, 5.877, None),  # 10
        (70.322, 24.966, 1.5168),
        (-66.665, 0.3, None),
        (-530.147, 3.0, 1.72916),
        (54.117, d14, None),
        (973.821, 7.621, 1.5168),  # 15
        (-51.054, 1.848, None),
        (-62.473, 2.1, 1.8061),
        (108.891, 6.261, None),
        (-95.303, 2.361, 1.59282),
        (117.009, 2.714, None),  # 20
        (134.391, 7.654, 1.58144),
        (-79.139, d22, None),
        (-570.068, 5.676, 1.54072),
        (-81.618, 4.377, None),
        (60.963, 6.287, 1.7433),  # 25
        (481.042, d26, None),
        (-95.349, 1.8, 1.437),
        (33.073, 8.783, None),
        (-70.043, 1.6, 1.437),
        (85.656, 1.194, None),  # 30
        (55.035, 5.642, 1.56732),
        (-76.211, d32, None),
        (0.0, 23.482, None),
        (-45.852, 6.041, 1.437),
        (-27.383, 2.773, None),  # 35
        (-25.258, 1.8, 1.8042),
        (-51.545, 1.05, None),
        (-283.941, 5.776, 1.437),
        (-47.115, 1.321, None),
        (127.283, 8.082, 1.437),  # 40
        (-52.227, 1.414, None),
        (-245.814, 2.0, 1.8061),
        (47.646, 2.649, None),
        (54.324, 8.631, 1.437),
        (-78.499, d45, None),  # 45
        (76.417, 5.993, 1.61997),
        (-383.554, 13.5, None),
        (0.0, 70.0, 1.5168),
        (0.0, 4.0, None),
        (0.0, 3.0, 1.48749),  # 50
        (0.0, 1.5, None),  # 51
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
# From surface 47, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[46:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 47, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[46:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 47, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[46:-1])
print(json.dumps(out))
