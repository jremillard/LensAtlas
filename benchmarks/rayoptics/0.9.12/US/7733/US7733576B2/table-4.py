"""Zoom projection lens, 10 elements, 21.2 to 25.39 mm, f/2.41 to 2.67. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d20, d22
    1: (9.12, 33.0, 0.456575),
    2: (2.0, 37.54, 0.350644),
}


def rows(d8, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (151.19, 3.01, 1.7725),  # 1
        (-392.957, 0.45, None),
        (43.13, 1.6, 1.834),
        (16.59, 5.1, None),
        (-118.627, 1.26, 1.713),  # 5
        (24.954, 6.94, None),
        (35.081, 4.5, 1.80518),
        (148.963, d8, None),
        (83.681, 2.79, 1.8061),
        (-83.681, 4.14, None),  # 10
        (35.068, 3.15, 1.56883),
        (-126.972, 0.51, None),
        (-46.068, 1.06, 1.84666),
        (-278.791, 12.25, None),
        (-87.24, 0.99, 1.80518),  # 15
        (36.812, 0.66, None),
        (158.33, 2.75, 1.713),
        (-33.385, 0.2, None),
        (58.777, 2.49, 1.6968),
        (-58.777, d20, None),  # 20
        (0.0, 3.0, 1.48749),
        (0.0, d22, None),  # 22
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
print(json.dumps(out))
