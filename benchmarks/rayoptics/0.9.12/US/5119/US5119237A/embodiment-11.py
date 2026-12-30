"""Zoom lens, 10 elements, 6.18 to 34.919 mm, f/2 to 3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.31  # no value depends on it

POSITIONS = {  # d4, d9, d10, d16, d24
    1: (1.0, 17.728, 11.577, 1.0, 1.560296),
    2: (11.157, 7.571, 7.595, 4.982, 1.560261),
    3: (17.728, 1.0, 1.522, 11.055, 1.560188),
}


def rows(d4, d9, d10, d16, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (25.2617, 1.2, 1.84666),  # 1
        (18.0644, 0.06, None),
        (18.3653, 3.9, 1.72916),
        (173.3607, d4, None),
        (77.0905, 0.9, 1.834),  # 5
        (8.3774, 2.72, None),
        (-11.5608, 0.8, 1.66446),
        (11.5608, 3.2, 1.84666),
        (-22.8295, d9, None),
        (0.0, d10, None),  # 10
        (16.4545, 2.7, 1.6968),
        (-35.2236, 0.15, None),
        (16.4424, 2.8, 1.60311),
        (-28.3114, 0.19, None),
        (-19.8134, 6.0, 1.80518),  # 15
        (18.9085, d16, None),
        (10.453, 1.0, 1.80518),
        (6.6401, 0.55, None),
        (10.2529, 2.4, 1.7495),
        (-80.9966, 2.0, None),  # 20
        (0.0, 3.5, 1.54771),
        (0.0, 1.0, None),
        (0.0, 0.6, 1.51633),
        (0.0, d24, None),  # 24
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
