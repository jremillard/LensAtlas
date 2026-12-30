"""Telecentric lens for magnifications 0.25 to 4, seventh embodiment. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d3, d7, d10
    1: (140.019, 55.08, 241.247, 144.873),
    2: (199.204, 67.4, 141.803, 172.813),
    3: (198.3, 92.3, 92.3, 198.32),
    4: (172.813, 141.803, 67.4, 199.207),
    5: (144.87, 241.268, 55.1, 139.989),
}


def rows(d3, d7, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (96.0, 3.0, 1.74),  # 1
        (30.2, 11.0, 1.6779),
        (-150.0, d3, None),
        (-39.0, 1.2, 1.54814),
        (18.3, 7.0, 1.62588),  # 5
        (-18.3, 1.2, 1.54814),
        (39.0, d7, None),
        (150.0, 11.0, 1.6779),
        (-30.2, 3.0, 1.74),
        (-96.0, d10, None),  # 10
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
out["image_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
out["image_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
out["image_3"] = focus(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_4"] = magnification(lens)
out["image_4"] = focus(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_5"] = magnification(lens)
out["image_5"] = focus(lens)
print(json.dumps(out))
