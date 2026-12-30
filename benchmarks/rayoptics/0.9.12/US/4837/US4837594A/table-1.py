"""Camera lens with a teleconverter that focuses, 93 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d11, d19
    1: (1e10, 2.0, 52.179),
    2: (987.1, 5.0, 49.179),
}


def rows(d11, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (38.6, 3.01, 1.781),  # 1
        (341.34, 0.12, None),
        (20.07, 3.45, 1.7495),
        (30.1, 1.39, None),
        (71.78, 1.21, 1.7006),  # 5
        (15.91, 9.42, None),
        (-13.38, 1.21, 1.6398),
        (-75.2, 3.98, 1.7545),
        (-18.2, 0.12, None),
        (639.96, 3.06, 1.6968),  # 10
        (-33.71, d11, None),
        (262.97, 1.1, 1.7425),
        (16.46, 8.0, 1.5927),
        (-25.7, 1.1, 1.7545),
        (71.0, 14.31, None),  # 15
        (-103.72, 1.5, 1.8052),
        (112.42, 0.53, None),
        (67.08, 8.0, 1.5111),
        (-31.44, d19, None),  # 19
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
