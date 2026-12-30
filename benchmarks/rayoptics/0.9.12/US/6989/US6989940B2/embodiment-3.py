"""Zoom projection lens, 1.4 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d7, d11, d14, d17
    1: (0.419, 0.004, 0.168, 0.417),
    2: (0.251, 0.033, 0.303, 0.422),
    3: (0.117, 0.077, 0.425, 0.39),
}


def rows(d7, d11, d14, d17):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (1.991, 0.092, 1.834),  # 1
        (16.98, 0.241, None),
        (0.0, 0.041, 1.497),
        (0.719, 0.242, None),
        (-1.261, 0.038, 1.64769),  # 5
        (2.826, 0.05, 1.83481),
        (0.0, d7, None),
        (2.265, 0.105, 1.755),
        (-2.265, 0.157, None),
        (0.793, 0.076, 1.804),  # 10
        (3.239, d11, None),
        (0.716, 0.105, 1.6516),
        (-1.715, 0.032, 1.69895),
        (0.434, d14, None),
        (-1.305, 0.029, 1.6516),  # 15
        (0.464, 0.107, 1.801),
        (-7.812, d17, None),
        (-0.56, 0.035, 1.7552),
        (6.234, 0.021, None),
        (-4.621, 0.103, 1.804),  # 20
        (-0.693, 0.004, None),
        (2.724, 0.074, 1.804),
        (-3.441, 0.022, None),
        (1.059, 0.154, 1.618),
        (0.0, 0.117, None),  # 25
        (0.0, 0.55, 1.51633),
        (0.0, 0.08558643, None),  # 27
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
