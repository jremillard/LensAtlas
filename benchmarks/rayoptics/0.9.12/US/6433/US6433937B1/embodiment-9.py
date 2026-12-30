"""Endoscope objective, 12 elements, 1 to 2.044 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.05  # no value depends on it

POSITIONS = {  # object distance, d9, d13, d22
    1: (10.0, 0.1463, 2.52, 2.89),
    2: (1.5, 2.3, 0.3664, 2.89),
}


def rows(d9, d13, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.3043, 1.883),  # 1
        (0.9931, 0.4974, None),
        (0.0, 0.3628, 1.514),
        (0.0, 0.6987, None),
        (-3.989, 0.2926, 1.84666),  # 5
        (3.989, 0.5969, 1.51633),
        (-1.4818, 0.2048, None),
        (3.7958, 0.4974, 1.6968),
        (-3.7958, d9, None),
        (0.0, 0.1364, None),  # 10
        (-2.8799, 0.1756, 1.6968),
        (1.3343, 0.4214, 1.80518),
        (2.6441, d13, None),
        (0.0, 0.8018, 1.72916),
        (-3.1328, 0.117, None),  # 15
        (3.1328, 0.8018, 1.72916),
        (0.0, 0.1908, None),
        (-8.6872, 0.2926, 1.84666),
        (2.0893, 1.229, 1.6223),
        (-13.0794, 0.1112, None),  # 20
        (0.0, 0.2341, 1.51633),
        (0.0, d22, None),  # 22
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


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_2"] = focus(lens)
print(json.dumps(out))
