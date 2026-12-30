"""Macro lens, 8 elements, 51.5 mm, f/2.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d12, d16
    1: (1e10, 3.6, 0.727, 38.49909),
    2: (135.854, 7.289, 2.336, 60.97513),
    3: (81.6126, 6.69, 6.107, 78.91646),
}


def rows(d6, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (61.2176, 2.5, 1.72),  # 1
        (-213.6049, 0.15, None),
        (18.286, 3.0, 1.7859),
        (29.1936, 0.72, None),
        (60.8301, 1.24, 1.58144),  # 5
        (14.7356, d6, None),
        (0.0, 3.3, None),
        (-18.2868, 2.74, 1.7618),
        (278.6021, 5.3, 1.7725),
        (-22.8068, 0.15, None),  # 10
        (43.1647, 2.9111, 1.72),
        (-122.2355, d12, None),
        (-5146.8708, 1.4, 1.51633),
        (30.3529, 2.08, None),
        (-398.4014, 2.41, 1.58144),  # 15
        (-53.695, d16, None),  # 16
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
