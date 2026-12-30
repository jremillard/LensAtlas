"""Zoom lens, 10 elements, 29.01 to 86.85 mm, f/4 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d15, d21
    1: (2.81, 15.47, 3.72, 37.979228),
    2: (14.66, 6.64, 3.11, 51.427863),
    3: (33.88, 1.19, 2.54, 63.940813),
}


def rows(d4, d10, d15, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (71.808, 1.8, 1.84666),  # 1
        (45.451, 0.59, None),
        (49.827, 6.51, 1.7725),
        (1298.844, d4, None),
        (58.773, 1.5, 1.60311),  # 5
        (13.827, 6.67, None),
        (-49.069, 1.3, 1.804),
        (29.327, 0.37, None),
        (23.437, 3.01, 1.80518),
        (211.349, d10, None),  # 10
        (0.0, 1.0, None),
        (14.977, 3.55, 1.651),
        (-267.84, 1.59, None),
        (-16.323, 1.5, 1.80518),
        (-82.655, d15, None),  # 15
        (-168.186, 4.0, 1.60717),
        (-15.887, 0.62, None),
        (43.236, 4.92, 1.48749),
        (-39.963, 2.83, None),
        (-11.847, 1.6, 1.834),  # 20
        (-24.372, d21, None),  # 21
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
