"""Zoom lens, 10 elements, 141.01 to 266.99 mm, f/4.2 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d8, d18
    1: (3.53, 30.7, 172.706689),
    2: (31.39, 16.84, 176.872676),
    3: (47.33, 2.97, 181.012542),
}


def rows(d3, d8, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (111.178, 3.5, 1.81265),  # 1
        (60.235, 8.86, 1.71615),
        (-6028.297, d3, None),
        (1232.586, 2.5, 1.77621),
        (64.385, 6.93, None),  # 5
        (-54.053, 2.5, 1.60548),
        (120.665, 4.36, 1.85501),
        (-290.544, d8, None),
        (131.491, 4.64, 1.60548),
        (-241.619, 0.2, None),  # 10
        (114.097, 4.11, 1.71615),
        (-1413.634, 17.49, None),
        (-103.677, 10.02, 1.73429),
        (106.554, 2.53, None),
        (3002.135, 4.15, 1.69979),  # 15
        (-120.317, 0.2, None),
        (386.058, 4.66, 1.69979),
        (-147.29, d18, None),  # 18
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
