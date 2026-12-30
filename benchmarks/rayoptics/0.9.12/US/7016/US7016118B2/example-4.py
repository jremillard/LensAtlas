"""Zoom projection lens, 30.8 to 37.0 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d13, d15, d20
    1: (6.99, 6.18, 0.7, 7.75, 0.65),
    2: (1.24, 4.35, 5.47, 6.95, 4.25),
}


def rows(d6, d11, d13, d15, d20):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (50.422, 1.8, 1.585),  # 1
        (20.305, 8.33, None),
        (-85.679, 1.55, 1.489),
        (34.782, 0.7, None),
        (32.941, 3.21, 1.839),  # 5
        (63.214, d6, None),
        (46.808, 5.39, 1.839),
        (-125.458, 4.06, None),
        (40.829, 6.45, 1.839),
        (-30.728, 1.35, 1.854),  # 10
        (95.5, d11, None),
        (351.139, 2.6, 1.489),
        (-73.84, d13, None),
        (37.539, 1.0, 1.62),
        (20.131, d15, None),  # 15
        (-13.771, 1.45, 1.854),
        (71.642, 8.08, 1.605),
        (-20.612, 0.15, None),
        (-348.059, 5.52, 1.699),
        (-37.013, d20, None),  # 20
        (76.357, 6.43, 1.812),
        (-82.064, 5.0, None),
        (0.0, 30.03, 1.518),
        (0.0, 2.837147, None),  # 24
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
print(json.dumps(out))
