"""Laser scanning lens, 6 elements, 100 to 70 mm, f/50. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 780.0  # nm
STOP = 1
EPD = 1.0  # no value depends on it

POSITIONS = {  # d1, d5, d13
    1: (10.0, 3.5, 141.150887),
    2: (24.75, 17.92, 111.978786),
}


def rows(d1, d5, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (0.0, d1, None),  # 1
        (-65.331, 4.71, 1.6),
        (-31.88, 4.0, None),
        (-18.857, 3.8, 1.67),
        (-88.425, d5, None),  # 5
        (-94.426, 16.47, 1.65),
        (-49.334, 0.5, None),
        (-173.86, 17.0, 1.6),
        (-78.584, 0.29, None),
        (-2461.05, 14.5, 1.6),  # 10
        (-143.2, 0.5, None),
        (671.0, 15.0, 1.6),
        (-274.69, d13, None),  # 13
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
