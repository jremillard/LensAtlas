"""Tele zoom with fixed rear part, 103.8 to 194.9 mm, F/4.5, example 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d21
    1: (1.11, 11.5, 61.185129),
    2: (37.42, 7.19, 61.156654),
    3: (55.16, 3.23, 61.15397),
}


def rows(d4, d9, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (95.99, 2.2, 1.80518),  # 1
        (60.61, 1.3, None),
        (63.52, 6.5, 1.61375),
        (-397.46, d4, None),
        (197.04, 1.8, 1.6968),  # 5
        (42.49, 4.24, None),
        (-39.35, 1.8, 1.713),
        (43.5, 4.0, 1.84666),
        (538.7, d9, None),
        (93.78, 6.5, 1.735),  # 10
        (-32.38, 1.9, 1.80518),
        (-53.89, 1.5, None),
        (0.0, 1.5, None),
        (77.08, 4.0, 1.713),
        (-449.05, 1.5, None),  # 15
        (-61.55, 1.8, 1.84666),
        (-180.62, 80.49, None),
        (-29.21, 2.0, 1.56732),
        (-37.91, 0.15, None),
        (-821.63, 3.5, 1.713),  # 20
        (-98.29, d21, None),  # 21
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
