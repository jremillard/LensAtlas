"""Zoom lens, 9 elements, 36 to 102.001 mm, f/3.7 to 10.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d12, d18
    1: (14.113, 4.783673),
    2: (7.396, 21.745835),
    3: (1.532, 63.696701),
}


def rows(d12, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (23.173, 2.25, 1.60342),  # 1
        (33.431, 2.8, None),
        (-23.168, 3.9, 1.84042),
        (-3790.358, 0.2, None),
        (26.015, 2.3, 1.79631),  # 5
        (12.01, 8.1, 1.53996),
        (-27.661, 0.2, None),
        (31.305, 1.75, 1.5168),
        (165.837, 0.97, None),
        (0.0, 1.2, None),  # 10
        (206.138, 1.2, 1.5186),
        (-37.741, d12, None),
        (-32.51, 2.3, 1.80454),
        (-20.189, 2.3, None),
        (-28.627, 1.2, 1.78797),  # 15
        (-354.033, 5.6, None),
        (-12.899, 1.2, 1.62041),
        (-35.195, d18, None),  # 18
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
