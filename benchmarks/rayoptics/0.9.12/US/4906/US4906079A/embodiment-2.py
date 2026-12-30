"""Zoom lens, 9 elements, 9.298 to 26.134 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d10, d25
    1: (0.6, 0.507, 14.577, 0.24341),
    2: (8.164, 1.276, 6.245, 0.243119),
    3: (14.352, 0.5, 0.832, 0.243542),
}


def rows(d4, d8, d10, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (21.6083, 1.2, 1.84666),  # 1
        (17.3958, 0.9, None),
        (19.7348, 5.9, 1.6968),
        (464.3241, d4, None),
        (30.9991, 0.9, 1.6968),  # 5
        (8.3828, 3.5, None),
        (-15.783, 1.0, 1.6968),
        (35.437, d8, None),
        (23.39, 2.0, 1.84666),
        (-119.7807, d10, None),  # 10
        (0.0, 1.5, None),
        (19.0913, 9.6237, 1.834),
        (-21.6849, 0.4, None),
        (-11.8618, 1.0, 1.84666),
        (17.4006, 2.2789, None),  # 15
        (52.7559, 4.0, 1.6968),
        (-13.2555, 0.15, None),
        (33.7589, 2.9, 1.6968),
        (-35.5295, 1.0, None),
        (0.0, 12.0, 1.51633),  # 20
        (0.0, 0.3, None),
        (0.0, 6.0, 1.54771),
        (0.0, 2.5, None),
        (0.0, 1.0, 1.51633),
        (0.0, d25, None),  # 25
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
