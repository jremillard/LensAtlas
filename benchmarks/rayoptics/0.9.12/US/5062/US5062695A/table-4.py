"""Zoom projection lens, 11 elements, 62.2 to 100 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d15, d21, d23
    1: (0.63, 14.19, 34.58, 0.0750789),
    2: (11.75, 12.11, 25.54, 0.09284907),
    3: (22.78, 13.48, 13.14, 0.06846714),
}


def rows(d5, d15, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (20.59, 1.88, 1.6195),  # 1
        (39.94, 0.52, None),
        (-313.66, 1.67, 1.713),
        (28.38, 0.63, None),
        (0.0, d5, None),  # 5
        (23.88, 5.65, 1.4931),
        (-83.13, 0.74, None),
        (28.24, 3.7, 1.4931),
        (256.78, 0.21, None),
        (25.17, 3.49, 1.4931),  # 10
        (103.26, 1.83, None),
        (-46.23, 4.22, 1.85),
        (20.25, 3.62, None),
        (72.05, 3.63, 1.6195),
        (-48.89, d15, None),  # 15
        (-18.94, 1.2, 1.7725),
        (566.01, 1.93, None),
        (-101.9, 3.65, 1.6129),
        (-68.99, 0.52, None),
        (90.7, 5.75, 1.6129),  # 20
        (-51.46, d21, None),
        (0.0, 3.14, 1.5168),
        (0.0, d23, None),  # 23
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
