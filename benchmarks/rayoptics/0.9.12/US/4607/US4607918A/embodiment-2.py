"""Zoom lens, 9 elements, 36 to 67.9 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d18
    1: (51.77, 38.512584),
    2: (1.05, 58.474286),
}


def rows(d6, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (95.636, 2.37, 1.7847),  # 1
        (30.107, 11.3, None),
        (-96.301, 1.71, 1.7725),
        (117.179, 2.48, None),
        (65.123, 6.4, 1.7847),  # 5
        (-159.522, d6, None),
        (135.394, 3.7, 1.4875),
        (-101.971, 0.1, None),
        (25.66, 6.85, 1.51633),
        (104.695, 0.1, None),  # 10
        (39.143, 4.5, 1.4875),
        (106.69, 5.76, None),
        (-67.737, 5.66, 1.71736),
        (23.237, 3.17, None),
        (65.718, 7.49, 1.713),  # 15
        (-25.189, 2.21, None),
        (-21.751, 1.5, 1.744),
        (-42.755, d18, None),  # 18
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
