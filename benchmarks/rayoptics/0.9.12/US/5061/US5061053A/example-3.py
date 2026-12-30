"""Zoom lens, 10 elements, 72 to 195 mm, f/4.1 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d18
    1: (8.41, 25.36, 41.620455),
    2: (30.45, 11.59, 54.042491),
    3: (37.38, 3.0, 67.52927),
}


def rows(d4, d9, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (59.96, 2.5, 1.80518),  # 1
        (40.809, 2.04, None),
        (42.353, 9.35, 1.51633),
        (-191.436, d4, None),
        (-74.943, 1.5, 1.6968),  # 5
        (75.209, 2.3, None),
        (-77.54, 1.6, 1.6968),
        (28.203, 3.9, 1.80518),
        (130.885, d9, None),
        (57.453, 6.77, 1.51633),  # 10
        (-25.515, 1.7, 1.80518),
        (-46.765, 0.1, None),
        (49.391, 3.05, 1.55963),
        (201.509, 33.71, None),
        (108.777, 3.6, 1.58267),  # 15
        (-192.015, 10.42, None),
        (-26.088, 1.7, 1.6583),
        (-65.67, d18, None),  # 18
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
