"""Zoom lens, 17 elements, 30 to 107 mm, f/4.3 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d31, d37
    1: (2.22767, 10.44476, 13.9291, 0.499964),
    2: (12.97537, 5.77799, 18.20035, 0.499881),
    3: (16.95514, 0.91398, 27.53438, 0.499747),
}


def rows(d5, d12, d31, d37):
    """Surfaces 1 to 37: radius (0 is flat), thickness, index."""
    return [
        (107.0898, 2.5, 1.51823),  # 1
        (-99.2726, 0.1, None),
        (28.8641, 1.1, 1.7847),
        (19.4065, 4.4, 1.49782),
        (623.6707, d5, None),  # 5
        (-101.683, 1.0, 1.741),
        (24.6928, 1.1, None),
        (-64.6171, 1.0, 1.741),
        (11.7906, 2.2, 1.84666),
        (114.2322, 1.2, None),  # 10
        (-18.8537, 1.0, 1.741),
        (-731.1191, d12, None),
        (0.0, 1.45757, None),
        (56.9161, 1.8, 1.5168),
        (-26.1469, 3.39604, None),  # 15
        (31.5479, 3.6, 1.49782),
        (-15.149, 1.1, 1.801),
        (-67.0657, 0.1, None),
        (13.3178, 3.2, 1.51742),
        (-143.8096, 2.1, None),  # 20
        (-114.9972, 1.1, 1.84666),
        (34.8934, 2.2, 1.48749),
        (-54.4846, 2.8255, None),
        (106.3359, 2.0, 1.80518),
        (-15.0924, 0.5, 1.8044),  # 25
        (15.0522, 1.4, None),
        (0.0, 1.7841, None),
        (20.5121, 2.1, 1.64769),
        (-30.0605, 1.1, None),
        (-10.0058, 1.0, 1.795),  # 30
        (-21.5527, d31, None),
        (0.0, 0.5, 1.5168),
        (0.0, 4.6, None),
        (0.0, 1.87, 1.5168),
        (0.0, 0.3, None),  # 35
        (0.0, 0.7, 1.5168),
        (0.0, d37, None),  # 37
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
