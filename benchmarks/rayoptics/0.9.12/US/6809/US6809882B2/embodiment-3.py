"""Zoom lens, 10 elements, 2.29 to 4.59 mm, f/1.45 to 1.76. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.11  # no value depends on it

POSITIONS = {  # d8, d9, d19, d21
    1: (15.01, 4.89, 3.49, -0.002625325),
    2: (5.93, 3.26, 5.12, -0.00229703),
    3: (2.21, 1.63, 6.76, -0.01617866),
}


def rows(d8, d9, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (20.89, 1.05, 1.7725),  # 1
        (7.17, 3.19, None),
        (36.93, 1.97, 1.7725),
        (8.45, 2.23, None),
        (-9.6, 0.93, 1.71736),  # 5
        (13.64, 0.47, None),
        (16.7, 2.54, 1.84665),
        (-14.69, d8, None),
        (0.0, d9, None),
        (18.56, 1.84, 1.80439),  # 10
        (-60.26, 1.97, None),
        (8.55, 2.76, 1.62041),
        (-48.53, 0.39, None),
        (-17.74, 2.98, 1.84665),
        (7.27, 0.39, None),  # 15
        (13.93, 1.8, 1.62041),
        (-17.8, 0.18, None),
        (20.52, 1.93, 1.69679),
        (-17.92, d19, None),
        (0.0, 3.32, 1.5168),  # 20
        (0.0, d21, None),  # 21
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
