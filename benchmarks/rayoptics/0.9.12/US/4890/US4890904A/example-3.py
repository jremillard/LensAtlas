"""Zoom lens, 16 elements, 36.1 to 204 mm, f/3.6 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13, d19, d30
    1: (1.0, 23.785, 12.371, 40.846222),
    2: (32.501, 3.155, 1.5, 87.352094),
}


def rows(d6, d13, d19, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (212.665, 2.4, 1.80518),  # 1
        (59.801, 1.682, None),
        (79.533, 7.1, 1.58913),
        (-501.029, 0.1, None),
        (52.302, 7.7, 1.6968),  # 5
        (-2605.157, d6, None),
        (311.872, 1.5, 1.83481),
        (24.494, 7.72, None),
        (-82.168, 1.5, 1.6968),
        (22.118, 6.2, 1.84666),  # 10
        (-260.732, 1.874, None),
        (-40.014, 1.5, 1.7725),
        (1919.0, d13, None),
        (2277.644, 4.0, 1.48749),
        (-47.23, 0.1, None),  # 15
        (34.021, 7.3, 1.48749),
        (-82.361, 1.409, None),
        (-44.731, 1.5, 1.834),
        (-2339.268, d19, None),
        (24.518, 10.155, 1.51821),  # 20
        (-89.639, 0.0, None),
        (-89.639, 1.7, 1.80518),
        (-629.12, 3.701, None),
        (62.283, 1.5, 1.834),
        (18.663, 7.6, 1.54072),  # 25
        (-395.74, 0.2, None),
        (69.236, 3.918, 1.64769),
        (-6788.994, 6.941, None),
        (-16.241, 1.7, 1.7725),
        (-26.094, d30, None),  # 30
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
