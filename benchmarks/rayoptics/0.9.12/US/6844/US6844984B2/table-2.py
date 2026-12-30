"""Zoom projection lens for a picture chip, 25.8 to 30 mm, F/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14
    1: (5.89, 18.21),
    2: (2.55, 21.56),
}


def rows(d6, d14):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (60.43, 1.8, 1.67341),  # 1
        (14.75, 4.14, None),
        (18.97, 2.94, 1.69413),
        (41.57, 1.8, None),
        (-76.63, 1.6, 1.52458),  # 5
        (76.63, d6, None),
        (17.15, 3.41, 1.83935),
        (39.81, 2.8, 1.7343),
        (11.97, 1.17, None),
        (24.76, 2.64, 1.77621),  # 10
        (-79.72, 0.2, None),
        (14.23, 4.6, 1.80832),
        (-17.4, 1.2, 1.65222),
        (10.37, d14, None),
        (35.48, 8.1, 1.67341),  # 15
        (-347.16, 6.0, None),  # 16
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
