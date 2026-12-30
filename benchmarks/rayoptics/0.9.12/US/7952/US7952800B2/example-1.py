"""Zoom relay lens of a microscope, magnification 1.5 to 0.857, example 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it
DISTANCE = 20.0  # of the object

POSITIONS = {  # d3, d6, d9, d12
    1: (1.0, 24.29, 14.82, 127.47),
    2: (47.03, 19.16, 1.0, 100.39),
    3: (63.09, 16.63, 7.61, 80.26),
}


def rows(d3, d6, d9, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-40.4525, 4.0, 1.7859),  # 1
        (-29.1136, 3.0, 1.80384),
        (-29.9569, d3, None),
        (-43.5707, 3.0, 1.7552),
        (-22.0222, 2.0, 1.76684),  # 5
        (102.9406, d6, None),
        (-601.8816, 5.0, 1.788),
        (-31.7644, 2.0, 1.71736),
        (-67.5321, d9, None),
        (243.9681, 5.0, 1.788),  # 10
        (-43.8524, 2.0, 1.79504),
        (-175.6264, d12, None),
        (0.0, 61.8, None),
        (71.445, 5.8, 1.5168),
        (-52.461, 3.0, 1.64769),  # 15
        (-176.758, 115.82, None),  # 16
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
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["magnification_2"] = magnification(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table, distance=DISTANCE)
out["magnification_3"] = magnification(lens)
out["bf_3"] = focus(lens)
out["pupil_1"] = None  # this program cannot calculate it
out["pupil_2"] = None  # this program cannot calculate it
out["pupil_3"] = None  # this program cannot calculate it
print(json.dumps(out))
