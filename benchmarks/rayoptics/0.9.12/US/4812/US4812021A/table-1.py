"""Copying lens with movable groups, magnification 0.653 to 1.53, wide angle. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d3, d8, d9, d14, d17
    1: (254.307, 28.17, 1.042, 1.042, 28.17, 254.307),
    2: (317.554, 30.014, 0.522, 0.522, 30.014, 188.536),
    3: (188.536, 30.014, 0.522, 0.522, 30.014, 317.554),
}


def rows(d3, d8, d9, d14, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (82.88, 8.014, 1.72825),  # 1
        (174.4465, 2.5, 1.6425),
        (39.6745, d3, None),
        (66.4647, 6.186, 1.834),
        (164.0424, 2.278, None),  # 5
        (358.5615, 13.898, 1.6727),
        (37.4018, 16.905, 1.6502),
        (0.0, d8, None),
        (0.0, d9, None),
        (0.0, 16.905, 1.6502),  # 10
        (-37.4018, 13.898, 1.6727),
        (-358.5615, 2.278, None),
        (-164.0424, 6.186, 1.834),
        (-66.4647, d14, None),
        (-39.6745, 2.5, 1.6425),  # 15
        (-174.4465, 8.014, 1.72825),
        (-82.88, d17, None),  # 17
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
out["length_1"] = None  # this program cannot calculate it
out["length_2"] = None  # this program cannot calculate it
print(json.dumps(out))
