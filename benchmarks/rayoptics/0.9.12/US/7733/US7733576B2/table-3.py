"""Zoom projection lens, 11 elements, 21.2 to 25.39 mm, f/2.38 to 2.67. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d22, d24
    1: (7.99, 33.0, 0.449335),
    2: (1.99, 37.65, 0.354747),
}


def rows(d10, d22, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (57.945, 3.97, 1.7725),  # 1
        (365.321, 0.2, None),
        (40.96, 1.6, 1.834),
        (14.89, 6.04, None),
        (-79.416, 1.26, 1.713),  # 5
        (24.955, 4.69, None),
        (29.843, 6.22, 1.80518),
        (-51.579, 0.35, None),
        (-40.481, 1.26, 1.7552),
        (143.804, d10, None),  # 10
        (169.932, 2.8, 1.8061),
        (-55.267, 0.77, None),
        (36.061, 3.24, 1.56883),
        (-97.685, 0.58, None),
        (-41.961, 1.2, 1.84666),  # 15
        (-152.983, 12.59, None),
        (-70.177, 2.1, 1.80518),
        (39.554, 0.66, None),
        (222.909, 2.7, 1.713),
        (-33.043, 0.2, None),  # 20
        (52.153, 2.64, 1.6968),
        (-52.153, d22, None),
        (0.0, 3.0, 1.48749),
        (0.0, d24, None),  # 24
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
# From surface 22, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[21:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
