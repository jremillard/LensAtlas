"""Zoom lens, 9 elements, 39.33 to 111.52 mm, f/3.97 to 8.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d12, d18
    1: (2.9, 3.28, 15.17, 6.083592),
    2: (13.56, 2.53, 6.89, 25.69073),
    3: (25.46, 0.9, 1.08, 54.96783),
}


def rows(d4, d9, d12, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (31.2, 1.4, 1.84666),  # 1
        (25.773, 0.7, None),
        (23.262, 2.2, 1.48749),
        (77.729, d4, None),
        (0.0, 3.15, None),  # 5
        (-12.954, 2.09, 1.51633),
        (-32.704, 1.6, None),
        (-48.8, 1.8, 1.72825),
        (-19.647, d9, None),
        (33.349, 1.1, 1.84666),  # 10
        (15.041, 4.0, 1.58913),
        (-35.709, d12, None),
        (-27.5, 2.8, 1.84666),
        (-18.907, 0.15, None),
        (-29.649, 1.4, 1.713),  # 15
        (-81.659, 4.25, None),
        (-18.302, 1.7, 1.7432),
        (-125.129, d18, None),  # 18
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
