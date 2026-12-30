"""Zoom lens, 12 elements, 1 to 12.01 mm, f/1.7 to 1.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d7, d13, d18, d23, d25
    1: (0.16, 5.81, 1.94, 1.01, 0.8674974),
    2: (3.48, 2.49, 1.26, 1.69, 0.8610981),
    3: (5.69, 0.27, 1.73, 1.22, 0.8704902),
}


def rows(d7, d13, d18, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (13.879, 0.302, 1.84666),  # 1
        (6.6375, 1.1117, 1.51633),
        (22.8527, 0.0404, None),
        (13.2082, 0.574, 1.72),
        (46.766, 0.0404, None),  # 5
        (6.1788, 0.8449, 1.72),
        (20.8885, d7, None),
        (10.4085, 0.1617, 1.7725),
        (1.4575, 0.827, None),
        (-4.4828, 0.1415, 1.6968),  # 10
        (3.5913, 0.1698, None),
        (3.1001, 0.4042, 1.84666),
        (17.0862, d13, None),
        (0.0, 0.2449, None),
        (5.3231, 0.4851, 1.72),  # 15
        (-5.3231, 0.1067, None),
        (-3.0365, 0.2021, 1.68893),
        (-4.7119, d18, None),
        (3.9957, 0.1617, 1.84666),
        (1.9037, 0.5215, 1.51633),  # 20
        (-19.9577, 0.0303, None),
        (4.2388, 0.4366, 1.48749),
        (-7.911, d23, None),
        (0.0, 1.0106, 1.51633),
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
