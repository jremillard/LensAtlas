"""Zoom projection lens, 17 elements, 21.25 to 42.49 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d14, d18, d22, d29, d33
    1: (28.51, 32.17, 2.8, 1.5, 0.5, 26.3415),
    2: (5.71, 11.21, 3.1, 23.98, 21.49, 26.34599),
}


def rows(d9, d14, d18, d22, d29, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (74.87, 8.18, 1.713),  # 1
        (226.84, 0.2, None),
        (54.94, 2.3, 1.6779),
        (30.07, 9.35, None),
        (253.9, 1.95, 1.80518),  # 5
        (48.01, 5.78, None),
        (-180.6, 5.19, 1.7725),
        (-56.14, 1.8, 1.497),
        (49.0, d9, None),
        (-368.01, 1.6, 1.713),  # 10
        (26.15, 12.2, 1.72047),
        (-53.42, 0.6, None),
        (-39.8, 1.4, 1.51742),
        (-72.37, d14, None),
        (0.0, 4.0, None),  # 15
        (63.85, 9.81, 1.497),
        (-25.64, 1.5, 1.51633),
        (-70.18, d18, None),
        (-46.73, 1.2, 1.834),
        (-79.18, 0.2, None),  # 20
        (273.76, 3.79, 1.48749),
        (-49.01, d22, None),
        (58.83, 1.2, 1.80518),
        (34.1, 5.29, None),
        (-21.47, 1.0, 1.83481),  # 25
        (87.3, 8.14, 1.51633),
        (-27.01, 0.2, None),
        (245.42, 8.29, 1.58913),
        (-34.68, d29, None),
        (75.91, 4.43, 1.58913),  # 30
        (0.0, 12.0, None),
        (0.0, 31.7, 1.51633),
        (0.0, d33, None),  # 33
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
print(json.dumps(out))
