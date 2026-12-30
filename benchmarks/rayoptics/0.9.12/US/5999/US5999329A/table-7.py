"""Zoom lens, 6 elements, 6.67 to 18.95 mm, f/4.12 to 7.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 7
EPD = 0.33  # no value depends on it

POSITIONS = {  # d2, d7, d11, d13
    1: (9.56, 1.0, 3.49, 0.4847),
    2: (3.5244, 1.5257, 7.0904, 2.4085),
    3: (1.35, 2.3298, 8.6233, 2.234),
}


def rows(d2, d7, d11, d13):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (218.5428, 0.8, 1.77621),  # 1
        (6.3192, d2, None),
        (9.3877, 1.1, 1.83962),
        (-18.8141, 0.1, None),
        (3.8661, 1.3, 1.48914),  # 5
        (23.8602, 0.3, None),
        (0.0, d7, None),
        (-11.6608, 0.8, 1.85504),
        (3.0676, 1.5, None),
        (69.9035, 1.3, 1.52033),  # 10
        (-5.927, d11, None),
        (-75.2361, 2.2, 1.77621),
        (-8.4665, d13, None),
        (0.0, 3.05, 1.51872),
        (0.0, 1.0, None),  # 15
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
