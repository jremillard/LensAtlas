"""Zoom lens, 15 elements, 200.02 to 390.03 mm, f/5.8 to 6.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 22  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d14, d22, d27
    1: (38.075, 26.483, 18.652, 68.49403),
    2: (62.168, 12.101, 8.94, 91.3895),
    3: (78.409, 3.801, 0.999, 107.6317),
}


def rows(d10, d14, d22, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (261.642, 2.5, 1.7495),  # 1
        (108.759, 0.1, None),
        (108.759, 8.0, 1.4952),
        (-207.571, 0.2, None),
        (96.329, 7.0, 1.48749),  # 5
        (-265.736, 2.0, 1.66446),
        (-2709.366, 3.0, None),
        (-178.334, 5.0, 1.7569),
        (-103.567, 1.926, 1.705),
        (-207.712, d10, None),  # 10
        (-83.651, 1.4, 1.6968),
        (64.171, 4.35, None),
        (87.3, 2.4, 1.7552),
        (-366.027, d14, None),
        (-100.969, 1.5, 1.84666),  # 15
        (50.672, 2.7, None),
        (413.244, 3.0, 1.5927),
        (-58.845, 1.4, None),
        (92.379, 2.4, 1.54072),
        (-117.153, 0.1, None),  # 20
        (49.906, 4.5, 1.48749),
        (-53.703, d22, None),
        (159.038, 1.2, 1.7545),
        (31.715, 3.3, None),
        (-222.323, 3.2, 1.67339),  # 25
        (-28.417, 1.21, 1.6968),
        (550.903, d27, None),  # 27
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
