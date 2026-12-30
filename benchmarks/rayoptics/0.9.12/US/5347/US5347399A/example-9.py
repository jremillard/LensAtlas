"""Zoom lens, 12 elements, 103 to 289.99 mm, f/4.6 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d17, d22
    1: (3.42, 42.75, 48.74, 48.602036),
    2: (21.62, 15.7, 49.74, 56.443432),
    3: (25.46, 1.4, 50.61, 66.009805),
}


def rows(d6, d11, d17, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (90.313, 6.0, 1.58913),  # 1
        (-593.956, 0.2, None),
        (131.475, 7.35, 1.497),
        (-119.943, 1.46, None),
        (-115.09, 2.3, 1.84666),  # 5
        (-407.937, d6, None),
        (480.577, 4.93, 1.80518),
        (-45.786, 1.5, 1.6968),
        (53.186, 4.43, None),
        (-48.92, 1.5, 1.7725),  # 10
        (215.808, d11, None),
        (97.078, 3.8, 1.618),
        (-139.717, 0.2, None),
        (41.128, 6.97, 1.497),
        (-72.166, 0.64, None),  # 15
        (-70.268, 1.4, 1.80518),
        (-1119.96, d17, None),
        (48.422, 3.0, 1.51454),
        (468.711, 2.05, None),
        (-31.838, 1.5, 1.804),  # 20
        (56.984, 4.0, 1.76182),
        (-104.439, d22, None),  # 22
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
