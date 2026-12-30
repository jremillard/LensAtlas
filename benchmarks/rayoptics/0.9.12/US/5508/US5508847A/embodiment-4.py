"""Zoom lens, 13 elements, 102.5 to 292 mm, f/4.62 to 5.69. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d8, d11, d18, d21
    1: (7.8656, 9.1243, 30.5065, 29.499, 38.7204),
    2: (37.2463, 17.6025, 8.5766, 13.57, 68.101),
    3: (58.5971, 12.2821, 5.7116, 0.4045, 89.4519),
}


def rows(d5, d8, d11, d18, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (244.826, 2.0, 1.80218),  # 1
        (60.389, 7.5, 1.49782),
        (-477.858, 0.2, None),
        (64.724, 7.2, 1.5186),
        (-515.076, d5, None),  # 5
        (-1586.105, 2.0, 1.75692),
        (23.033, 3.6, 1.80458),
        (105.851, d8, None),
        (-39.172, 2.0, 1.77279),
        (-112.696, 2.3, 1.80458),  # 10
        (-58.945, d11, None),
        (55.181, 2.5, 1.86074),
        (31.581, 3.0, None),
        (386.036, 4.0, 1.5186),
        (-104.239, 0.5, None),  # 15
        (37.534, 4.8, 1.56384),
        (-33.568, 1.5, 1.6727),
        (-51.35, d18, None),
        (1121.194, 2.5, 1.80458),
        (-39.387, 1.8, 1.80411),  # 20
        (34.827, d21, None),  # 21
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
