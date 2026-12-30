"""Zoom relay lens of a microscope, magnification 1.5 to 0.857, example 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it
DISTANCE = 18.06  # of the object

POSITIONS = {  # d3, d6, d9, d12
    1: (1.93, 24.06, 15.93, 127.59),
    2: (40.83, 18.1, 11.91, 98.67),
    3: (53.14, 14.83, 22.2, 79.34),
}


def rows(d3, d6, d9, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-41.10414, 4.0, 1.7859),  # 1
        (-27.57384, 3.0, 1.80384),
        (-29.09286, d3, None),
        (-42.66255, 3.0, 1.7552),
        (-23.02371, 2.0, 1.76684),  # 5
        (96.55612, d6, None),
        (-264.10341, 5.0, 1.788),
        (-29.63222, 2.0, 1.71736),
        (-60.22013, d9, None),
        (-1228.31671, 5.0, 1.788),  # 10
        (-35.7704, 2.0, 1.79504),
        (-94.062, d12, None),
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
