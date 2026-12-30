"""Zoom projection lens, 12 elements, 21.15 to 25.33 mm, f/2.38 to 2.67. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d24, d26
    1: (8.23, 33.0, 0.444487),
    2: (1.96, 37.66, 0.34741),
}


def rows(d10, d24, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (74.336, 3.57, 1.7725),  # 1
        (831.593, 0.2, None),
        (39.814, 1.44, 1.8061),
        (14.811, 5.65, None),
        (-91.273, 1.26, 1.713),  # 5
        (25.635, 5.18, None),
        (31.826, 4.53, 1.80518),
        (-275.807, 0.58, None),
        (-77.639, 1.26, 1.7552),
        (1421.383, d10, None),  # 10
        (-748.693, 2.15, 1.7725),
        (-66.416, 0.2, None),
        (74.493, 2.15, 1.801),
        (-2736.302, 0.8, None),
        (45.232, 3.06, 1.56384),  # 15
        (-76.845, 0.39, None),
        (-45.186, 1.09, 1.84666),
        (-245.645, 12.49, None),
        (-79.877, 2.75, 1.80518),
        (39.608, 0.64, None),  # 20
        (208.768, 2.71, 1.713),
        (-33.037, 0.2, None),
        (57.598, 2.53, 1.6968),
        (-56.43, d24, None),
        (0.0, 3.0, 1.48749),  # 25
        (0.0, d26, None),  # 26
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
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[23:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
