"""Relay lens at natural size, NA 0.32, for deep red light. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it
DISTANCE = 0.99  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 12.7, 1.512802),  # 1
    (0.0, 2.0, None),
    (-684.98492, 5.0, 1.790843),
    (90.83981, 19.9, None),
    (-155.98445, 12.0, 1.739564),  # 5
    (-81.13535, 26.4, None),
    (-291.02215, 22.0, 1.765243),
    (-78.87721, 0.5, None),
    (80.15732, 20.0, 1.765243),
    (-1340.7257, 3.0, None),  # 10
    (57.57686, 18.0, 1.584386),
    (-137.15029, 4.0, 1.790843),
    (36.71642, 13.5, None),
    (0.0, 13.5, None),
    (-36.71642, 4.0, 1.790843),  # 15
    (137.15029, 18.0, 1.584386),
    (-57.57686, 3.0, None),
    (1340.7257, 20.0, 1.765243),
    (-80.15732, 0.5, None),
    (78.87721, 22.0, 1.765243),  # 20
    (291.02215, 26.4, None),
    (81.13535, 12.0, 1.739564),
    (155.98445, 19.9, None),
    (-90.83981, 5.0, 1.790843),
    (684.98492, 2.0, None),  # 25
    (0.0, 12.7, 1.512802),
    (0.0, 0.99, None),  # 27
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["bf"] = focus(lens)
out["total_length"] = None  # this program cannot calculate it
print(json.dumps(out))
