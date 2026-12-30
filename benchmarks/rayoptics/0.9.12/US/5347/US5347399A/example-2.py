"""Zoom lens, 12 elements, 103.01 to 290 mm, f/4.6 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d20
    1: (3.0, 42.61, 50.017973),
    2: (16.85, 23.08, 55.715953),
    3: (22.5, 3.0, 70.214833),
}


def rows(d5, d10, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (88.429, 7.53, 1.58913),  # 1
        (-227.793, 0.2, None),
        (88.881, 8.05, 1.48749),
        (-155.392, 2.5, 1.80518),
        (387.921, d5, None),  # 5
        (303.035, 6.86, 1.80518),
        (-45.166, 1.5, 1.6968),
        (45.166, 4.64, None),
        (-45.166, 1.5, 1.7725),
        (231.781, d10, None),  # 10
        (67.813, 4.55, 1.62299),
        (-121.199, 0.2, None),
        (40.705, 5.96, 1.48749),
        (-79.36, 1.5, 1.80518),
        (259.905, 46.55, None),  # 15
        (43.799, 3.19, 1.51742),
        (861.507, 1.86, None),
        (-34.528, 1.5, 1.7725),
        (34.528, 4.81, 1.68893),
        (-130.016, d20, None),  # 20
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
