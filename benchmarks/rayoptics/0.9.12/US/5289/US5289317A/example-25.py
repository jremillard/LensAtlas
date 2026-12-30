"""Zoom lens, 11 elements, 34.3 to 139.26 mm, f/3.5 to 9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d16, d22
    1: (25.75, 10.57, 10.98),
    2: (7.47, 5.32, 42.41),
    3: (1.03, 2.92, 82.21),
}


def rows(d4, d16, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (-95.76, 1.5, 1.883),  # 1
        (28.21, 2.0, None),
        (30.66, 4.0, 1.75604),
        (174.67, d4, None),
        (2510.44, 2.73, 1.497),  # 5
        (-43.69, 0.16, None),
        (34.42, 3.21, 1.51742),
        (-46.88, 1.07, 1.84666),
        (1364.49, 0.16, None),
        (14.79, 3.78, 1.617),  # 10
        (53.52, 1.98, None),
        (0.0, 0.72, None),
        (-169.23, 3.11, 1.834),
        (14.37, 0.92, None),
        (24.83, 2.73, 1.62045),  # 15
        (-37.0, d16, None),
        (-62.25, 3.0, 1.5927),
        (-18.34, 2.45, None),
        (-17.86, 1.2, 1.72916),
        (-75.25, 4.45, None),  # 20
        (-14.46, 1.2, 1.48749),
        (-31.06, d22, None),  # 22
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
