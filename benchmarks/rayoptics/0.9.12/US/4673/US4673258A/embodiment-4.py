"""Zoom lens, 9 elements, 82.5 to 195 mm, f/3.5 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d14, d17
    1: (3.5, 41.483, 18.614, 38.363898),
    2: (34.453, 19.757, 9.386, 60.323477),
    3: (58.497, 3.5, 1.6, 76.867726),
}


def rows(d4, d8, d14, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (75.891, 2.0, 1.80518),  # 1
        (50.677, 1.049, None),
        (54.549, 6.5, 1.6968),
        (-3361.57, d4, None),
        (-67.627, 1.5, 1.618),  # 5
        (80.318, 0.714, None),
        (109.461, 2.5, 1.80518),
        (23781.2, d8, None),
        (79.463, 1.3, 1.84666),
        (32.734, 1.311, None),  # 10
        (38.62, 4.0, 1.58913),
        (-99.087, 0.15, None),
        (43.225, 3.5, 1.5168),
        (-81.389, d14, None),
        (-118.662, 3.5, 1.80518),  # 15
        (-28.002, 1.8, 1.67003),
        (30.748, d17, None),  # 17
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
