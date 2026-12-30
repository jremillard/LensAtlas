"""Zoom lens for reproduction, magnification -0.1890 to -0.3780. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 12
EPD = 1.0  # no value depends on it
DISTANCE = 2.0  # of the object

POSITIONS = {  # d2, d6, d16, d18
    1: (230.2897, 29.7051, 28.5829, 1.200496),
    2: (235.1693, 15.2261, 38.1824, 1.200498),
    3: (230.0, 2.1, 56.4779, 1.200884),
}


def rows(d2, d6, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (0.0, 3.0, 1.52428),  # 1
        (0.0, d2, None),
        (217.3806, 1.2, 1.80086),
        (28.4034, 6.8, None),
        (34.6976, 3.4, 1.76168),  # 5
        (67.6395, d6, None),
        (51.1099, 2.8, 1.77074),
        (-75.1121, 0.1, None),
        (21.2438, 6.8, 1.49926),
        (-38.6473, 2.0, 1.80945),  # 10
        (24.6119, 3.5, None),
        (0.0, 12.57, None),
        (-465.9257, 2.75, 1.79192),
        (-31.6905, 11.0, None),
        (-19.5524, 1.5, 1.6998),  # 15
        (-46.6133, d16, None),
        (0.0, 0.8, 1.52428),
        (0.0, d18, None),  # 18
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
table = rows(*POSITIONS[1])
lens = build(table, distance=DISTANCE)
out["magnification_1"] = magnification(lens)
out["image_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["magnification_2"] = magnification(lens)
out["image_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table, distance=DISTANCE)
out["magnification_3"] = magnification(lens)
out["image_3"] = focus(lens)
print(json.dumps(out))
