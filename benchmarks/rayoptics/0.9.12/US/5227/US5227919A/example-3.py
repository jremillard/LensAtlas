"""Zoom lens, 12 elements, 141 to 266.99 mm, f/4.2 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d22
    1: (3.48, 28.36, 175.27738),
    2: (31.23, 15.68, 178.251763),
    3: (47.77, 3.0, 178.438095),
}


def rows(d5, d10, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (114.491, 3.2, 1.85501),  # 1
        (73.067, 8.23, 1.60548),
        (-586.907, 0.2, None),
        (124.195, 3.16, 1.60548),
        (153.714, d5, None),  # 5
        (-598.485, 2.2, 1.77621),
        (65.786, 6.26, None),
        (-57.697, 2.2, 1.60548),
        (93.237, 4.6, 1.85501),
        (-389.529, d10, None),  # 10
        (276.232, 4.28, 1.60548),
        (-138.926, 0.2, None),
        (91.269, 4.63, 1.71615),
        (-888.411, 1.69, None),
        (-131.983, 2.5, 1.73429),  # 15
        (-390.509, 20.0, None),
        (-544.918, 2.5, 1.76859),
        (105.061, 2.94, None),
        (3622.722, 4.0, 1.69979),
        (-135.322, 0.2, None),  # 20
        (837.878, 4.14, 1.69979),
        (-157.598, d22, None),  # 22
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
