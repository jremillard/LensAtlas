"""Zoom lens, 15 elements, 35.91 to 77.79 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d15, d21, d28
    1: (18.02, 40.13, 6.91, 13.17, 38.537283),
    2: (17.94, 2.52, 21.23, 2.94, 48.796401),
}


def rows(d4, d8, d15, d21, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (684.66, 2.62, 1.80518),  # 1
        (-1055.76, 0.2, None),
        (149.76, 2.1, 1.713),
        (53.3, d4, None),
        (-488.25, 2.0, 1.7725),  # 5
        (44.81, 0.53, None),
        (43.27, 3.5, 1.84666),
        (78.34, d8, None),
        (84.43, 1.2, 1.84666),
        (30.98, 7.2, 1.55963),  # 10
        (-1529.08, 0.15, None),
        (50.67, 6.0, 1.6516),
        (-110.42, 0.15, None),
        (40.57, 3.3, 1.6516),
        (71.98, d15, None),  # 15
        (0.0, 1.5, None),
        (-145.1, 3.0, 1.84666),
        (-34.13, 1.2, 1.60311),
        (112.83, 2.0, None),
        (-42.83, 1.4, 1.60311),  # 20
        (66.44, d21, None),
        (347.07, 5.0, 1.55963),
        (-26.27, 1.5, 1.80518),
        (-35.22, 0.15, None),
        (104.39, 5.0, 1.713),  # 25
        (-51.25, 5.44, None),
        (-30.94, 1.35, 1.84666),
        (-84.63, d28, None),  # 28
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
