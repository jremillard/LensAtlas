"""Zoom projection lens, 9 elements, 64.38 to 122.31 mm, f/3.13 to 4.02. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d18
    1: (69.27, 122.785514),
    2: (22.84, 144.253156),
    3: (-1.6, 165.724214),
}


def rows(d8, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (127.181, 3.65, 1.51825),  # 1
        (1675.586, 0.15, None),
        (53.831, 2.4, 1.71615),
        (31.903, 13.38, None),
        (-75.273, 2.0, 1.72341),  # 5
        (97.047, 0.15, None),
        (61.114, 5.0, 1.70443),
        (-484.365, d8, None),
        (141.192, 4.5, 1.69979),
        (-99.292, 1.44, None),  # 10
        (-56.75, 5.0, 1.51977),
        (-155.115, 21.35, None),
        (-53.441, 5.0, 1.76859),
        (256.296, 1.46, None),
        (-393.012, 8.45, 1.72341),  # 15
        (-59.587, 0.15, None),
        (310.345, 6.85, 1.71615),
        (-74.5, d18, None),  # 18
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
