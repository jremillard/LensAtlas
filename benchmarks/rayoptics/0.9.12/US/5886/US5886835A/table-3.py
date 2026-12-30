"""Relay lens at natural size, NA 0.32, for deep red light. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it
DISTANCE = 1.02  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 12.7, 1.512802),  # 1
    (0.0, 2.0, None),
    (3588.457, 5.0, 1.790843),
    (69.81578, 12.8, None),
    (-173.60419, 11.0, 1.74585),  # 5
    (-87.04525, 44.5, None),
    (-1934.1848, 19.0, 1.690665),
    (-88.92216, 0.2, None),
    (100.55292, 18.0, 1.690665),
    (-329.89164, 0.2, None),  # 10
    (57.58631, 16.0, 1.584386),
    (331.54986, 1.5, None),
    (1345.026, 4.0, 1.790843),
    (40.76241, 12.1, None),
    (0.0, 12.1, None),  # 15
    (-40.76241, 4.0, 1.790843),
    (-1345.026, 1.5, None),
    (-331.54986, 16.0, 1.584386),
    (-57.58631, 0.2, None),
    (329.89164, 18.0, 1.690665),  # 20
    (-100.55292, 0.2, None),
    (88.92216, 19.0, 1.690665),
    (1934.1848, 44.5, None),
    (87.04525, 11.0, 1.74585),
    (173.60419, 12.8, None),  # 25
    (-69.81578, 5.0, 1.790843),
    (-3588.457, 2.0, None),
    (0.0, 12.7, 1.512802),
    (0.0, 1.02, None),  # 29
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
