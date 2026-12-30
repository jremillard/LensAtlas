"""Telephoto lens, 13 elements, 195 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d10, d16, d23
    1: (1e10, 19.0, 15.541, 64.705072),
    2: (1680.1, 26.8726, 7.6684, 64.758572),
}


def rows(d10, d16, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (127.7528, 13.0, 1.49782),  # 1
        (611.7092, 0.3, None),
        (95.4761, 21.0, 1.49782),
        (-551.5251, 4.0, 1.7335),
        (172.3337, 1.0, None),  # 5
        (85.7595, 10.0, 1.49782),
        (227.7262, 1.0, None),
        (84.075, 3.0, 1.77279),
        (40.7485, 22.0, 1.49782),
        (718.7147, d10, None),  # 10
        (-280.356, 4.0, 1.80384),
        (-88.3062, 3.0, 1.67025),
        (65.1793, 4.0, None),
        (-240.8586, 7.0, 1.84042),
        (-40.661, 3.0, 1.64),  # 15
        (48.0239, d16, None),
        (0.0, 1.2, None),
        (87.9799, 5.0, 1.7481),
        (-135.744, 2.6, None),
        (-45.0, 3.0, 1.79504),  # 20
        (-107.1007, 3.0, None),
        (-362.7077, 4.5, 1.67025),
        (-52.8708, d23, None),  # 23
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
