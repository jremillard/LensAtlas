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
    1: (233.0212, 28.9529, 24.5754, 1.199737),
    2: (237.9157, 14.7269, 33.9067, 1.199624),
    3: (232.9998, 1.8, 51.7493, 1.199009),
}


def rows(d2, d6, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (0.0, 3.0, 1.52428),  # 1
        (0.0, d2, None),
        (-774.2855, 1.2, 1.80832),
        (30.6267, 5.0, None),
        (37.3384, 3.4, 1.72311),  # 5
        (130.2154, d6, None),
        (54.7353, 2.5, 1.80832),
        (-78.2626, 0.1, None),
        (20.7766, 7.25, 1.49926),
        (-38.2768, 2.0, 1.81184),  # 10
        (22.6357, 4.0, None),
        (0.0, 11.0, None),
        (-416.0174, 3.0, 1.80832),
        (-33.5784, 15.5, None),
        (-21.657, 1.5, 1.62286),  # 15
        (-56.6042, d16, None),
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
