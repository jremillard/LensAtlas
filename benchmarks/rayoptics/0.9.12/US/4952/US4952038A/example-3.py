"""Zoom lens, 8 elements, 39 to 61 mm, f/4.1 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d14, d16
    1: (2.531, 16.662, 8.302973),
    2: (10.481, 7.168, 23.30364),
}


def rows(d4, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (21.524, 1.7, 1.84666),  # 1
        (15.0, 0.0, None),
        (15.0, 8.113, 1.7725),
        (39.629, d4, None),
        (-32.095, 1.0, 1.834),  # 5
        (13.29, 0.0, None),
        (13.29, 2.025, 1.68893),
        (-87.745, 3.403, None),
        (160.437, 1.617, 1.6935),
        (-19.304, 0.62, None),  # 10
        (-10.585, 1.0, 1.80518),
        (-25.845, 0.236, None),
        (-130.709, 2.092, 1.7495),
        (-13.742, d14, None),
        (-17.099, 1.7, 1.6968),  # 15
        (-74.413, d16, None),  # 16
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
