"""Copying zoom lens, -1.41 to -0.64 times, 207 mm, F/6.7, 7 lenses. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d10, d14
    1: (330.58, 11.85, 432.82),
    2: (398.084, 5.0, 372.178),
    3: (493.548, 16.7, 265.021),
}


def rows(d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (46.168, 4.23, 1.60548),  # 1
        (133.789, 2.16, None),
        (-666.586, 2.5, 1.54345),
        (44.7, 10.42, None),
        (69.752, 5.72, 1.70346),  # 5
        (-118.653, 7.22, None),
        (-55.07, 2.25, 1.62409),
        (105.47, 7.19, None),
        (-538.83, 7.41, 1.66152),
        (-52.737, d10, None),  # 10
        (-95.041, 6.96, 1.61686),
        (-44.695, 4.06, None),
        (-43.275, 4.0, 1.70557),
        (-130.527, d14, None),  # 14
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
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
