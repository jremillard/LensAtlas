"""Zoom lens, 10 elements, 28.98 to 77.36 mm, f/3.45 to 5.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d17, d21
    1: (34.01, 3.19, 37.889725),
    2: (12.05, 18.05, 37.872428),
    3: (1.34, 37.39, 37.854025),
}


def rows(d8, d17, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (123.832, 2.7, 1.58913),  # 1
        (419.833, 0.15, None),
        (45.002, 1.5, 1.70154),
        (17.317, 10.48, None),
        (-67.469, 1.3, 1.63854),  # 5
        (46.156, 0.34, None),
        (30.336, 4.28, 1.72825),
        (190.281, d8, None),
        (32.896, 2.7, 1.6968),
        (-169.409, 1.15, None),  # 10
        (0.0, 0.0, None),
        (20.953, 2.5, 1.6516),
        (63.706, 0.84, None),
        (-225.623, 8.29, 1.74077),
        (16.291, 1.22, None),  # 15
        (45.41, 2.36, 1.57501),
        (-40.133, d17, None),
        (-54.996, 1.3, 1.65844),
        (82.97, 0.38, None),
        (130.239, 3.66, 1.51742),  # 20
        (-37.937, d21, None),  # 21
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
