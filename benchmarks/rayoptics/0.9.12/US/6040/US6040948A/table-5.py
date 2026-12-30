"""Zoom lens, 10 elements, 100 to 153.8 mm, f/4.63 to 7.13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d13, d21
    1: (4.76, 17.46, 18.841948),
    2: (5.29, 1.97, 70.825217),
}


def rows(d10, d13, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (48.8739, 4.69, 1.713),  # 1
        (93.4123, 5.06, None),
        (-70.3083, 2.63, 1.80236),
        (246.3973, 10.31, None),
        (-487.5404, 4.07, 1.48749),  # 5
        (-106.1721, 0.18, None),
        (49.149, 1.9, 1.64769),
        (30.2817, 0.42, None),
        (34.9311, 7.81, 1.56384),
        (-82.5127, d10, None),  # 10
        (0.0, 5.11, None),
        (290.1405, 9.49, 1.48749),
        (-290.1405, d13, None),
        (-98.7423, 8.15, 1.6485),
        (-35.0651, 4.48, None),  # 15
        (-33.1503, 3.05, 1.80236),
        (-163.3521, 8.41, None),
        (-37.3695, 4.11, 1.80236),
        (-111.093, 0.18, None),
        (-147.2812, 5.96, 1.80517),  # 20
        (-85.4218, d21, None),  # 21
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
