"""Zoom lens, 13 elements, 71.97 to 202.54 mm, f/4.12 to 5.78. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d10, d22
    1: (3.267, 22.259, 43.457),
    2: (24.111, 12.756, 46.289),
    3: (31.609, 1.399, 64.317),
}


def rows(d3, d10, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (47.017, 1.4, 1.80518),  # 1
        (34.546, 7.0, 1.5168),
        (-439.705, d3, None),
        (-95.125, 1.0, 1.6935),
        (58.63, 1.6, None),  # 5
        (-161.645, 1.0, 1.6935),
        (32.668, 3.6, 1.78472),
        (-240.205, 1.1, None),
        (-51.674, 1.0, 1.6935),
        (505.18, d10, None),  # 10
        (1289.983, 2.9, 1.48749),
        (-47.947, 0.11, None),
        (41.295, 5.7, 1.5168),
        (-39.96, 1.0, 1.80518),
        (345.901, 0.25, None),  # 15
        (34.254, 3.56, 1.5168),
        (704.282, 17.9, None),
        (64.837, 1.0, 1.744),
        (19.19, 4.25, 1.5927),
        (-64.982, 9.0, None),  # 20
        (-21.305, 1.0, 1.6968),
        (-228.613, d22, None),  # 22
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
