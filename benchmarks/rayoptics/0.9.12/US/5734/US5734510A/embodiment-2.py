"""Zoom lens, 9 elements, 105 to 135 mm, f/2.8 to 3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12, d18
    1: (5.5, 19.71, 38.393074),
    2: (11.81, 1.82, 80.795073),
}


def rows(d6, d12, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (89.316, 3.5, 1.7859),  # 1
        (891.631, 9.2, None),
        (34.846, 4.1, 1.834),
        (92.863, 1.16, None),
        (253.905, 1.5, 1.80518),  # 5
        (30.768, d6, None),
        (0.0, 5.0, None),
        (-24.463, 1.8, 1.68893),
        (-100.263, 6.62, 1.744),
        (-31.189, 0.15, None),  # 10
        (256.752, 4.3, 1.72),
        (-68.812, d12, None),
        (203.49, 3.24, 1.7552),
        (-84.468, 5.38, None),
        (-64.514, 1.5, 1.883),  # 15
        (38.903, 6.22, None),
        (40.236, 3.8, 1.51633),
        (663.651, d18, None),  # 18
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
