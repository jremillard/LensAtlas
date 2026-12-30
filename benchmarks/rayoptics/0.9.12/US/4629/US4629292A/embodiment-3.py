"""Zoom lens, 12 elements, 72 to 205 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d13, d21
    1: (2.125, 30.606, 16.374, 58.514817),
    2: (27.179, 19.727, 2.2, 58.513685),
    3: (42.027, 1.369, 5.71, 58.513083),
}


def rows(d5, d10, d13, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (181.497, 2.5, 1.76182),  # 1
        (72.645, 6.45, 1.58913),
        (-702.67, 0.2, None),
        (82.059, 5.2, 1.58913),
        (3277.44, d5, None),  # 5
        (-343.864, 3.58, 1.84666),
        (-39.041, 1.5, 1.713),
        (51.689, 3.78, None),
        (-44.877, 1.5, 1.6968),
        (264.786, d10, None),  # 10
        (112.32, 5.8, 1.56883),
        (-29.355, 1.45, 1.7552),
        (-56.261, d13, None),
        (36.247, 6.0, 1.56883),
        (675.795, 7.18, None),  # 15
        (-138.188, 2.0, 1.80518),
        (172.386, 20.4, None),
        (171.169, 5.0, 1.58144),
        (-54.411, 9.48, None),
        (-25.62, 1.8, 1.713),  # 20
        (-48.663, d21, None),  # 21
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
