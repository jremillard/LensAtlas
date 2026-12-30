"""Zoom lens, 11 elements, 1 to 2.91 mm, f/2.5 to 2.64. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d14, d22, d24
    1: (0.19, 2.68, 0.77, 0.43, 0.595963),
    2: (1.22, 1.65, 0.62, 0.58, 0.597273),
    3: (2.34, 0.53, 0.44, 0.76, 0.597287),
}


def rows(d5, d11, d14, d22, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (8.953, 0.24, 1.84666),  # 1
        (5.578, 0.78, 1.603112),
        (-104.382, 0.04, None),
        (4.326, 0.48, 1.696797),
        (9.404, d5, None),  # 5
        (5.786, 0.15, 1.804),
        (1.573, 0.47, None),
        (-16.219, 0.13, 1.772499),
        (1.399, 0.2, None),
        (1.698, 0.39, 1.84666),  # 10
        (4.827, d11, None),
        (0.0, 0.26, None),
        (81.118, 0.19, 1.743198),
        (-4.514, d14, None),
        (1.345, 0.47, 1.804),  # 15
        (-366.584, 0.07, None),
        (-3.524, 0.14, 1.84666),
        (1.39, 0.34, None),
        (-4.888, 0.3, 1.696797),
        (-1.76, 0.04, None),  # 20
        (2.765, 0.47, 1.772499),
        (-10.891, d22, None),
        (0.0, 0.93, 1.51633),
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
