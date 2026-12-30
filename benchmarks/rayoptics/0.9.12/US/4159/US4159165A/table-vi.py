"""Zoom lens, 10 elements, 24.5 to 47 mm, f/3.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d19
    1: (28.258, 40.1641),
    2: (1.0, 59.37163),
}


def rows(d10, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (56.156, 7.293, 1.517),  # 1
        (320.266, 0.1, None),
        (83.131, 3.444, 1.804),
        (25.469, 5.142, None),
        (75.186, 2.0, 1.804),  # 5
        (28.026, 2.864, None),
        (63.621, 2.5, 1.643),
        (26.621, 4.844, None),
        (30.017, 4.0, 1.805),
        (75.243, d10, None),  # 10
        (55.23, 14.15, 1.603),
        (-18.062, 2.1, 1.805),
        (-38.684, 2.0, None),
        (18.81, 3.5, 1.596),
        (116.243, 1.062, None),  # 15
        (-102.385, 5.319, 1.785),
        (20.23, 2.213, None),
        (-232.898, 2.193, 1.786),
        (-26.201, d19, None),  # 19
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
