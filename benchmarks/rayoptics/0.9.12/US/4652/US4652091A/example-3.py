"""Zoom lens, 8 elements, 100 to 150 mm, f/5 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10, d16
    1: (4.76, 3.55, 53.056042),
    2: (14.33, 37.4, 19.307324),
}


def rows(d6, d10, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (58.55, 4.69, 1.744),  # 1
        (4312.23, 8.64, None),
        (33.51, 6.82, 1.54771),
        (414.82, 0.57, None),
        (-3571.51, 3.74, 1.69895),  # 5
        (37.04, d6, None),
        (51.98, 1.23, 1.76182),
        (25.81, 4.71, None),
        (-102.79, 3.73, 1.84666),
        (-115.91, d10, None),  # 10
        (-35.38, 3.76, 1.54771),
        (-371.36, 1.76, None),
        (-3124.65, 6.71, 1.834),
        (-67.7, 11.26, None),
        (151.47, 10.0, 1.713),  # 15
        (-87.38, d16, None),  # 16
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
