"""Zoom lens, 12 elements, 12.5 to 49 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14  # not given in the patent
EPD = 0.63  # no value depends on it

POSITIONS = {  # d5, d10, d12, d22
    1: (0.1, 23.87, 5.68, 13.39752),
    2: (21.66, 2.45, 5.54, 13.39834),
}


def rows(d5, d10, d12, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (104.999, 7.29, 1.54771),  # 1
        (-55.249, 0.84, 1.80518),
        (-183.803, 0.07, None),
        (33.22, 6.03, 1.6516),
        (123.546, d5, None),  # 5
        (41.695, 1.17, 1.883),
        (11.412, 6.93, None),
        (-31.362, 0.76, 1.48749),
        (15.191, 3.48, 1.80518),
        (56.996, d10, None),  # 10
        (-17.074, 1.25, 1.618),
        (-24.203, d12, None),
        (526.735, 2.12, 1.7725),
        (-35.906, 9.21, None),
        (20.524, 3.36, 1.56873),  # 15
        (-268.84, 0.1, None),
        (13.705, 3.5, 1.51821),
        (63.658, 0.89, None),
        (-6730.378, 4.45, 1.80518),
        (10.283, 5.49, None),  # 20
        (21.604, 5.67, 1.67),
        (-90.913, d22, None),  # 22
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
