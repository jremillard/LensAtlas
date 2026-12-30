"""Zoom reproduction lens, 6 elements, 328.45 to 346.99 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d2, d6, d7, d11, d13
    1: (633.55118, 1.32131, 10.617455, 10.617455, 1.32131, 639.1644),
    2: (713.07223, 1.74549, 10.193275, 10.193275, 1.74549, 559.8467),
    3: (801.66997, 3.40436, 8.534145, 8.534145, 3.40436, 472.0272),
}


def rows(d2, d6, d7, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (63.59093, 18.3327, 1.5891),  # 1
        (803.84066, d2, None),
        (944.25897, 7.48157, 1.5919),
        (50.66843, 9.55523, None),
        (90.96731, 7.83895, 1.6031),  # 5
        (156.23565, d6, None),
        (0.0, d7, None),
        (-156.23565, 7.83895, 1.6031),
        (-90.96731, 9.55523, None),
        (-50.66843, 7.48157, 1.5919),  # 10
        (-944.25897, d11, None),
        (-803.84066, 18.3327, 1.5891),
        (-63.59093, d13, None),  # 13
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
print(json.dumps(out))
