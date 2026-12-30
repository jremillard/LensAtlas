"""Zoom lens with attachment, 26 elements, 38.354 to 402.72 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 22  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d13, d18, d21, d44
    1: (1.53121, 108.35377, 5.1081, 79.53832),
    2: (103.9129, 6.1374, 4.9428, 79.53813),
}


def rows(d13, d18, d21, d44):
    """Surfaces 1 to 44: radius (0 is flat), thickness, index."""
    return [
        (245.25, 5.1, 1.6968),  # 1
        (105.57, 28.72, None),
        (-190.07, 4.2, 1.6968),
        (2210.7, 0.2, None),
        (203.74, 10.12, 1.69895),  # 5
        (557.176, 10.25337, None),
        (-5852.3, 14.63, 1.62041),
        (-166.67, 0.3, None),
        (256.47, 4.5, 1.84666),
        (107.35, 26.34, 1.62041),  # 10
        (-489.9, 0.3, None),
        (104.18, 16.51, 1.62041),
        (362.86, d13, None),
        (200.01, 2.0, 1.804),
        (41.996, 11.57, None),  # 15
        (-47.853, 2.0, 1.804),
        (63.411, 4.95, 1.92286),
        (-309.498, d18, None),
        (-59.508, 1.7, 1.757),
        (65.395, 7.51, 1.74077),  # 20
        (-265.93, d21, None),
        (-2210.7, 8.02, 1.51633),
        (-53.607, 0.5, None),
        (99.262, 10.78, 1.48749),
        (-46.232, 1.4, 1.8061),  # 25
        (-206.12, 1.12, None),
        (44.832, 3.45, 1.48749),
        (55.486, 0.5, None),
        (40.135, 2.2, 1.80518),
        (28.641, 14.48, 1.48749),  # 30
        (-119.24, 4.47, None),
        (53.243, 3.33, 1.64),
        (71.46, 11.36, None),
        (-64.966, 4.68, 1.80518),
        (-25.29, 1.2, 1.7725),  # 35
        (37.632, 7.76, None),
        (142.29, 8.62, 1.50137),
        (-100.33, 2.0, None),
        (105.57, 1.7, 1.834),
        (39.996, 10.09, 1.64),  # 40
        (263.87, 0.3, None),
        (61.244, 2.0, 1.7495),
        (34.731, 9.51, 1.50137),
        (133.78, d44, None),  # 44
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
print(json.dumps(out))
