"""Zoom lens, 16 elements, 7.28 to 55.46 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.36  # no value depends on it

POSITIONS = {  # d8, d13, d18, d30
    1: (0.8, 41.8, 2.8, 14.7817),
    2: (29.3, 2.0, 14.1, 14.81375),
}


def rows(d8, d13, d18, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (-67.2, 1.9, 1.805),  # 1
        (105.0, 1.9, None),
        (116.0, 8.3, 1.574),
        (-60.8, 4.9, None),
        (187.0, 4.4, 1.643),  # 5
        (-187.0, 0.1, None),
        (45.4, 5.7, 1.656),
        (166.0, d8, None),
        (93.2, 3.8, 1.805),
        (-52.2, 1.0, 1.62),  # 10
        (16.6, 4.9, None),
        (-37.9, 1.0, 1.744),
        (41.2, d13, None),
        (77.7, 0.8, 1.741),
        (30.0, 3.8, 1.652),  # 15
        (-30.0, 0.1, None),
        (19.9, 2.7, 1.72),
        (78.2, d18, None),
        (-41.1, 0.9, 1.62),
        (17.4, 1.9, None),  # 20
        (0.0, 8.2, 1.569),
        (0.0, 5.05, None),
        (17.8, 4.2, 1.57),
        (-49.7, 3.5, None),
        (-16.5, 2.4, 1.847),  # 25
        (16.5, 1.35, None),
        (-585.0, 3.8, 1.569),
        (-12.4, 0.2, None),
        (18.9, 3.1, 1.62),
        (-23.3, d30, None),  # 30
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
