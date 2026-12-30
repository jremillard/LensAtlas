"""Zoom lens, 12 elements, 103 to 289.96 mm, f/4.6 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d16, d21
    1: (3.0, 44.31, 43.9, 51.664088),
    2: (19.97, 17.28, 44.74, 60.875584),
    3: (23.73, 3.0, 45.46, 70.63669),
}


def rows(d6, d11, d16, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (80.506, 8.03, 1.51633),  # 1
        (-187.913, 0.2, None),
        (104.658, 6.68, 1.48749),
        (-170.111, 1.8, None),
        (-136.031, 2.3, 1.80518),  # 5
        (976.036, d6, None),
        (500.974, 5.06, 1.80518),
        (-44.147, 1.5, 1.6968),
        (52.192, 4.41, None),
        (-46.818, 1.5, 1.7725),  # 10
        (241.997, d11, None),
        (56.851, 4.88, 1.60311),
        (-135.202, 0.2, None),
        (41.396, 6.0, 1.48749),
        (-75.589, 1.5, 1.80518),  # 15
        (225.333, d16, None),
        (47.815, 2.93, 1.58144),
        (343.172, 2.05, None),
        (-30.524, 1.5, 1.8061),
        (38.653, 4.2, 1.76182),  # 20
        (-95.907, d21, None),  # 21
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
