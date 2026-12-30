"""Zoom lens, 13 elements, 14 to 42 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.7  # no value depends on it

POSITIONS = {  # d5, d10, d12, d25
    1: (0.6, 12.9984, 4.9325, 23.292585),
    2: (8.838, 5.073, 4.598, 23.313206),
    3: (14.867, 2.828, 0.854, 23.25962),
}


def rows(d5, d10, d12, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (84.1276, 1.16, 1.80518),  # 1
        (29.0902, 7.3, 1.62012),
        (-273.1915, 0.17, None),
        (28.7778, 5.6, 1.62012),
        (203.0683, d5, None),  # 5
        (29.7145, 1.04, 1.734),
        (11.3398, 3.95, None),
        (-21.5403, 1.04, 1.6935),
        (15.9303, 3.1, 1.84666),
        (1554.6274, d10, None),  # 10
        (-14.7944, 1.0, 1.6968),
        (-36.0319, d12, None),
        (50.3787, 2.6753, 1.7495),
        (-29.8033, 0.6469, None),
        (0.0, 2.0, None),  # 15
        (20.2193, 5.3125, 1.6935),
        (-440.8891, 0.8, None),
        (-25.3662, 1.4008, 1.84666),
        (18.0976, 1.8984, None),
        (104.9452, 3.0, 1.56873),  # 20
        (-33.8872, 6.0137, None),
        (-1877.6563, 3.6497, 1.48749),
        (-18.1673, 0.1342, None),
        (27.7264, 3.3156, 1.48749),
        (-111.3847, d25, None),  # 25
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
