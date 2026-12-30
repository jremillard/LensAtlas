"""Endoscope objective, 13 elements, 1 to 2.188 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # object distance, d12, d15, d24
    1: (8.44, 0.1983, 2.5899, 2.5704),
    2: (1.409, 2.4116, 0.3767, 2.5704),
}


def rows(d12, d15, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.3027, 1.883),  # 1
        (0.9703, 0.5098, None),
        (0.0, 0.3609, 1.514),
        (0.0, 0.0175, None),
        (0.0, 0.2328, 1.51633),  # 5
        (0.0, 0.5254, None),
        (-3.7253, 0.5239, 1.84666),
        (3.7253, 0.4482, 1.51742),
        (-1.5512, 0.0882, None),
        (2.5908, 0.5239, 1.51633),  # 10
        (-2.5908, 0.0255, None),
        (0.0, d12, None),
        (-2.8644, 0.1746, 1.6968),
        (1.3271, 0.4191, 1.80518),
        (2.6298, d15, None),  # 15
        (0.0, 0.7975, 1.72916),
        (-3.1159, 1.3849, None),
        (3.1159, 0.7975, 1.72916),
        (0.0, 0.1946, None),
        (-8.6404, 0.291, 1.84666),  # 20
        (2.078, 1.2224, 1.6228),
        (-13.009, 0.1106, None),
        (0.0, 0.2328, 1.51633),
        (0.0, d24, None),  # 24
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
