"""Zoom lens, 9 elements, 36 to 68 mm, f/3.71 to 5.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d18
    1: (28.09724, 9.80868, 44.302154),
    2: (12.76604, 14.10148, 55.340331),
    3: (2.28664, 10.32888, 69.591842),
}


def rows(d6, d11, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (42.9538, 1.7, 1.7481),  # 1
        (18.6729, 9.0, None),
        (-1257.1068, 1.2, 1.7481),
        (67.2504, 0.5, None),
        (27.7414, 3.6, 1.79504),  # 5
        (51.393, d6, None),
        (34.7935, 4.0, 1.6516),
        (-22.9172, 1.0, 1.60342),
        (313.8602, 1.0, None),
        (17.8387, 1.0, 1.75692),  # 10
        (15.378, d11, None),
        (0.0, 0.0, None),
        (18.7094, 4.0, 1.7495),
        (45.8231, 1.5, None),
        (-368.2824, 6.0, 1.72825),  # 15
        (17.8973, 2.0, None),
        (39.4924, 4.5, 1.717),
        (-68.5074, d18, None),  # 18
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
