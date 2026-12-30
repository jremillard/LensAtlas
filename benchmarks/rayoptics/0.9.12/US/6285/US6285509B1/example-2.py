"""Zoom projection lens, 12 elements, 100 to 158.97 mm, f/2.3 to 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d13, d15, d21, d25
    1: (39.86, 27.3, 39.54, 2.76, 38.222274),
    2: (15.98, 41.55, 28.81, 23.12, 38.224008),
    3: (3.17, 53.99, 13.83, 38.48, 38.216276),
}


def rows(d8, d13, d15, d21, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (249.961, 12.42, 1.60311),  # 1
        (-411.372, 0.55, None),
        (205.115, 4.42, 1.51633),
        (58.412, 26.29, None),
        (-76.525, 4.14, 1.51633),  # 5
        (273.991, 1.38, None),
        (144.155, 7.18, 1.80518),
        (477.185, d8, None),
        (238.906, 7.45, 1.834),
        (-238.906, 0.41, None),  # 10
        (236.764, 16.01, 1.72),
        (-56.537, 3.31, 1.76182),
        (-373.8, d13, None),
        (-112.532, 3.31, 1.48749),
        (112.532, d15, None),  # 15
        (-189.788, 17.94, 1.6968),
        (-59.517, 2.76, None),
        (-58.018, 4.97, 1.80518),
        (-105.595, 1.38, None),
        (-1913.013, 11.04, 1.63854),  # 20
        (-201.683, d21, None),
        (205.826, 15.46, 1.63854),
        (-385.215, 9.66, None),
        (0.0, 82.82, 1.51633),
        (0.0, d25, None),  # 25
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
