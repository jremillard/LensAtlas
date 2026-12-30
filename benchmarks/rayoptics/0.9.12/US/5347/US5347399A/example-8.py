"""Zoom lens, 12 elements, 103.02 to 290 mm, f/4.6 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d22
    1: (4.08, 42.45, 46.958514),
    2: (19.88, 22.11, 51.490239),
    3: (25.88, 1.49, 66.138248),
}


def rows(d6, d11, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (95.277, 6.03, 1.58913),  # 1
        (-775.105, 0.2, None),
        (116.45, 7.73, 1.497),
        (-116.45, 0.75, None),
        (-117.694, 2.64, 1.84666),  # 5
        (-412.588, d6, None),
        (453.0, 5.1, 1.80518),
        (-44.85, 1.5, 1.6968),
        (51.555, 4.5, None),
        (-48.28, 1.5, 1.7725),  # 10
        (237.774, d11, None),
        (99.383, 3.78, 1.618),
        (-135.348, 0.2, None),
        (40.801, 6.73, 1.497),
        (-71.34, 0.65, None),  # 15
        (-69.208, 1.54, 1.80518),
        (-1037.058, 49.14, None),
        (47.73, 3.17, 1.51742),
        (-2275.0, 1.8, None),
        (-34.106, 1.5, 1.8061),  # 20
        (34.106, 4.74, 1.78472),
        (-211.464, d22, None),  # 22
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
