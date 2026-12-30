"""Zoom projection lens, 24 elements, 13.113 to 19.123 mm, f/2.35 to 2.49. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 35
EPD = 0.66  # no value depends on it

POSITIONS = {  # d14, d24, d28, d34, d47
    1: (22.145, 21.301, 4.553, 33.496, 6.0),
    2: (24.285, 9.926, 16.065, 21.907, 15.313),
    3: (20.709, 4.23, 25.954, 12.948, 23.654),
}


def rows(d14, d24, d28, d34, d47):
    """Surfaces 1 to 53: radius (0 is flat), thickness, index."""
    return [
        (107.961, 6.5, 1.62299),  # 1
        (63.012, 16.13, None),
        (97.716, 5.2, 1.72916),
        (51.627, 23.623, None),
        (198.65, 4.3, 1.59282),  # 5
        (67.006, 15.763, None),
        (262.938, 15.397, 1.58144),
        (-99.819, 6.3, None),
        (192.621, 3.9, 1.6727),
        (60.224, 5.869, None),  # 10
        (69.713, 25.005, 1.5168),
        (-67.218, 0.3, None),
        (-506.317, 3.0, 1.72916),
        (54.644, d14, None),
        (0.0, 2.5, 1.497),  # 15
        (258.251, 3.775, None),
        (191.145, 8.483, 1.5168),
        (-52.042, 1.899, None),
        (-63.124, 2.1, 1.8061),
        (100.73, 6.445, None),  # 20
        (-92.181, 2.219, 1.59282),
        (126.471, 2.627, None),
        (142.856, 7.402, 1.58144),
        (-83.59, d24, None),
        (-651.42, 5.728, 1.54072),  # 25
        (-77.174, 3.18, None),
        (62.457, 6.321, 1.7433),
        (614.29, d28, None),
        (-91.827, 1.8, 1.437),
        (33.223, 9.085, None),  # 30
        (-69.012, 1.601, 1.437),
        (88.747, 1.192, None),
        (55.969, 5.658, 1.56732),
        (-74.304, d34, None),
        (0.0, 23.791, None),  # 35
        (-45.63, 6.055, 1.437),
        (-27.25, 2.755, None),
        (-25.217, 1.8, 1.8042),
        (-51.423, 1.104, None),
        (-252.79, 5.67, 1.437),  # 40
        (-47.734, 1.215, None),
        (113.932, 8.19, 1.437),
        (-53.039, 1.38, None),
        (-272.111, 2.0, 1.8061),
        (46.953, 2.642, None),  # 45
        (53.365, 8.693, 1.437),
        (-78.197, d47, None),
        (81.41, 5.907, 1.61997),
        (-330.39, 13.5, None),
        (0.0, 70.0, 1.5168),  # 50
        (0.0, 4.0, None),
        (0.0, 3.0, 1.48749),
        (0.0, 1.5, None),  # 53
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
# From surface 49, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[48:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 49, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[48:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 49, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[48:-1])
print(json.dumps(out))
