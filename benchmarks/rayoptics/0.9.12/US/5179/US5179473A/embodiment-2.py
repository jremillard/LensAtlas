"""Zoom projection lens, 9 elements, 67.53 to 121.55 mm, f/3.13 to 4.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d18
    1: (50.35, 122.933459),
    2: (18.33, 145.382878),
    3: (0.54, 167.83245),
}


def rows(d8, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (305.877, 3.2, 1.51825),  # 1
        (-305.877, 0.15, None),
        (46.808, 2.4, 1.71615),
        (29.83, 11.9, None),
        (-59.391, 2.0, 1.72341),  # 5
        (104.139, 0.5, None),
        (63.525, 4.3, 1.70443),
        (-347.662, d8, None),
        (164.553, 4.4, 1.69979),
        (-93.213, 1.87, None),  # 10
        (-48.941, 2.2, 1.51977),
        (-96.441, 23.1, None),
        (-57.136, 4.5, 1.76859),
        (242.797, 1.54, None),
        (-399.533, 5.15, 1.72341),  # 15
        (-60.255, 0.15, None),
        (302.634, 7.4, 1.71615),
        (-69.357, d18, None),  # 18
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
