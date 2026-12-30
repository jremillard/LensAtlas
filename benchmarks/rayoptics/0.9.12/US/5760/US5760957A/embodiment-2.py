"""Zoom lens, 17 elements, 9.533 to 53.067 mm, f/1.28 to 1.41. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15  # not given in the patent
EPD = 0.48  # no value depends on it

POSITIONS = {  # d6, d11, d13, d30
    1: (1.8, 28.89, 1.9, 8.78),
    2: (27.72, 3.58, 1.64, 8.735),
}


def rows(d6, d11, d13, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (83.572, 1.773, 1.80575),  # 1
        (41.943, 0.421, None),
        (45.154, 6.359, 1.58867),
        (-1744.713, 0.101, None),
        (35.989, 6.007, 1.58876),  # 5
        (340.671, d6, None),
        (113.711, 0.927, 1.58946),
        (13.304, 4.59, None),
        (-20.221, 0.992, 1.69689),
        (17.723, 2.989, 1.80546),  # 10
        (450.398, d11, None),
        (-21.232, 0.948, 1.60312),
        (-70.944, d13, None),
        (113.777, 3.927, 1.71292),
        (-26.415, 4.985, None),  # 15
        (34.378, 3.936, 1.71272),
        (-55.061, 1.364, None),
        (-23.07, 1.02, 1.8052),
        (-169.207, 13.23, None),
        (77.934, 3.785, 1.51679),  # 20
        (-27.003, 0.28, None),
        (24.624, 4.996, 1.51695),
        (-38.639, 1.85, None),
        (-23.493, 1.035, 1.84692),
        (-61.252, 0.92, None),  # 25
        (0.0, 1.352, 1.5444),
        (0.0, 1.646, 1.5168),
        (0.0, 0.527, 1.5444),
        (0.0, 2.638, 1.5444),
        (0.0, d30, None),  # 30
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
print(json.dumps(out))
