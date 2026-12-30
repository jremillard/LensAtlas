"""Projection lens, 13 elements, 87.1 to 104.7 mm, f/12.6 to 10.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.0  # no value depends on it

POSITIONS = {  # d1, d6, d12, d21, d23
    1: (1.0, 5.7, 2.6, 19.05, -8.675e-06),
    2: (9.39, 4.02, 4.28, 10.66, -3.8198e-06),
    3: (15.98, 2.53, 5.77, 4.07, -5.278e-06),
}


def rows(d1, d6, d12, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (0.0, d1, None),  # 1
        (18.37, 4.1, 1.5176),
        (-97.62, 1.1, 1.85),
        (60.84, 0.15, None),
        (25.51, 2.2, 1.6405),  # 5
        (55.42, d6, None),
        (26.6, 4.0, 1.5174),
        (-43.02, 1.2, 1.85),
        (14.66, 3.8, 1.4875),
        (76.29, 2.8, None),  # 10
        (51.51, 3.8, 1.6889),
        (-39.05, d12, None),
        (-15.56, 4.0, 1.5927),
        (-10.68, 1.3, 1.85),
        (-3320.49, 6.5, None),  # 15
        (85.54, 4.8, 1.7847),
        (-58.83, 2.9, None),
        (-25.61, 2.1, 1.85),
        (-98.07, 7.8, None),
        (-26.37, 6.2, 1.7495),  # 20
        (-23.01, d21, None),
        (0.0, 3.0, 1.5168),
        (0.0, d23, None),  # 23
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
