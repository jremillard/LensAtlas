"""Zoom lens, 10 elements, 50 to 192 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d14, d18
    1: (67.831, 22.834, 19.14724),
    2: (39.358, 21.846, 34.59324),
    3: (12.593, 22.208, 69.54146),
    4: (2.696, 22.925, 102.0259),
}


def rows(d4, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (-81.235, 2.5, 1.729),  # 1
        (64.727, 0.19, None),
        (64.688, 4.5, 1.813),
        (230.458, d4, None),
        (116.205, 6.5, 1.56),  # 5
        (-118.23, 0.15, None),
        (59.886, 12.5, 1.489),
        (-96.191, 2.0, 1.813),
        (557.537, 0.15, None),
        (28.53, 15.4, 1.489),  # 10
        (410.187, 3.2, 1.633),
        (25.976, 2.95, None),
        (37.52, 5.74, 1.489),
        (105.944, d14, None),
        (-19.584, 2.33, 1.614),  # 15
        (-40.587, 0.2, None),
        (103.944, 3.76, 1.792),
        (-781.97, d18, None),  # 18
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["f_front"] = None  # this program cannot calculate it
print(json.dumps(out))
