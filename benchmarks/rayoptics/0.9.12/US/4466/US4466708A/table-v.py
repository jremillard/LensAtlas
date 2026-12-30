"""Zoom lens, 11 elements, 71 to 197.97 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d19
    1: (1.5, 66.39, 39.7988),
    2: (15.96, 33.69, 38.1872),
    3: (21.07, 1.5, 35.77357),
}


def rows(d5, d10, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (81.68, 3.5, 1.805),  # 1
        (42.51, 9.5, 1.658),
        (-676.67, 0.35, None),
        (77.45, 6.6, 1.487),
        (1302.78, d5, None),  # 5
        (-470.54, 2.0, 1.743),
        (47.24, 4.8, None),
        (-80.37, 2.0, 1.743),
        (28.12, 5.0, 1.805),
        (186.79, d10, None),  # 10
        (60.07, 3.5, 1.487),
        (-184.06, 0.2, None),
        (34.35, 6.5, 1.487),
        (-75.82, 1.5, 1.728),
        (192.84, 48.78, None),  # 15
        (-19.45, 2.0, 1.806),
        (-42.98, 0.3, None),
        (186.54, 4.0, 1.717),
        (-75.15, d19, None),  # 19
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
