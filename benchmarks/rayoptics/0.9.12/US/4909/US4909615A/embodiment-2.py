"""Projection zoom lens for microfilm, 32.4 to 45 mm, F/5, 8 lenses. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d10, d15
    1: (6.0, 1.0, 12.6),
    2: (2.36, 6.32, 6.284),
    3: (0.34, 10.01, 1.591),
}


def rows(d9, d10, d15):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (19.127, 2.3, 1.6676),  # 1
        (730.156, 2.5, None),
        (-18.973, 2.65, 1.683),
        (34.338, 3.3, None),
        (97.167, 2.8, 1.5688),  # 5
        (-16.729, 0.4, None),
        (32.699, 1.0, 1.6734),
        (19.129, 3.1, 1.6031),
        (-71.296, d9, None),
        (0.0, d10, None),  # 10
        (-25.223, 2.4, 1.805),
        (65.263, 5.3, None),
        (590.702, 1.2, 1.72),
        (35.602, 2.5, 1.666),
        (214.217, d15, None),  # 15
        (0.0, 3.0, 1.52),  # 16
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
out["image_1"] = None  # this program cannot calculate it
out["image_2"] = None  # this program cannot calculate it
out["image_3"] = None  # this program cannot calculate it
print(json.dumps(out))
