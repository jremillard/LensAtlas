"""Zoom lens, 10 elements, 38.619 to 109.945 mm, f/4 to 8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d8, d10, d13, d19
    1: (2.125, 4.375, 4.1434, 15.9476, 9.931692),
    2: (16.5725, 1.875, 6.6434, 1.5, 51.62792),
}


def rows(d3, d8, d10, d13, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (43.2237, 3.875, 1.5186),  # 1
        (-38.2584, 1.5, 1.86074),
        (-65.4191, d3, None),
        (-22.06, 1.25, 1.77279),
        (16.25, 0.875, None),  # 5
        (17.29, 1.875, 1.80518),
        (78.6427, 0.625, None),
        (0.0, d8, None),
        (99.3991, 1.75, 1.56883),
        (-26.2202, d10, None),  # 10
        (56.0487, 3.846, 1.5186),
        (-10.7462, 1.5, 1.80518),
        (-18.9186, d13, None),
        (-56.7251, 2.875, 1.80518),
        (-23.4677, 2.354, None),  # 15
        (-26.0576, 1.375, 1.84042),
        (-47.4149, 2.675, None),
        (-18.3407, 1.5, 1.77279),
        (697.3458, d19, None),  # 19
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
