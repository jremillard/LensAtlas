"""Zoom lens, 10 elements, 9.27 to 26.19 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d9, d11, d27
    1: (1.0, 0.6, 15.111, 0.124126),
    2: (8.701, 2.0, 6.01, 0.124127),
    3: (14.811, 0.6, 1.3, 0.124122),
}


def rows(d4, d9, d11, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (23.6472, 1.6, 1.80518),  # 1
        (16.7013, 0.28, None),
        (17.5352, 5.8, 1.6968),
        (907.2892, d4, None),
        (120.0459, 0.9, 1.8061),  # 5
        (9.1514, 2.4, None),
        (-17.6886, 0.9, 1.62374),
        (12.0419, 2.1, 1.80518),
        (86.2931, d9, None),
        (36.4059, 1.6, 1.80518),  # 10
        (-195.7855, d11, None),
        (0.0, 1.6, None),
        (21.5363, 2.8, 1.7495),
        (-21.5363, 0.28, None),
        (-10.8515, 6.2, 1.80518),  # 15
        (28.8749, 0.32, None),
        (114.8081, 3.1, 1.60311),
        (-12.0037, 0.15, None),
        (31.5718, 2.7, 1.60311),
        (-25.3377, 13.15, None),  # 20
        (0.0, 1.0, 1.51633),
        (0.0, 4.8, 1.54771),
        (0.0, 1.0, None),
        (0.0, 0.7, 1.51633),
        (0.0, 0.31, None),  # 25
        (0.0, 0.6, 1.48749),
        (0.0, d27, None),  # 27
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
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[19:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[19:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[19:-1])
print(json.dumps(out))
