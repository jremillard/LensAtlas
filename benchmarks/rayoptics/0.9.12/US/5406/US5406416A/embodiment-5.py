"""Zoom lens, 11 elements, 28.8 to 83 mm, f/4 to 8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d12, d18, d22
    1: (13.1479, 0.8511, 11.4567, 9.1226),
    2: (7.6479, 6.3511, 4.053, 28.0754),
    3: (1.1479, 12.8511, 0.5345, 49.7131),
}


def rows(d4, d12, d18, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (31.1891, 1.5, 1.6968),  # 1
        (13.0801, 4.5, None),
        (15.6988, 3.0, 1.80518),
        (18.9336, d4, None),
        (21.7135, 2.3, 1.65844),  # 5
        (68.6147, 0.1, None),
        (14.4899, 2.2, 1.6228),
        (21.7186, 1.1, None),
        (-3038.8263, 1.0, 1.80518),
        (20.0592, 1.0, None),  # 10
        (547.9474, 2.1, 1.6968),
        (-24.5654, d12, None),
        (0.0, 2.1, None),
        (131.2018, 3.3, 1.56883),
        (-10.0662, 1.0, 1.806),  # 15
        (-16.2873, 1.4, None),
        (-7.1404, 1.6, 1.74443),
        (-7.951, d18, None),
        (-25.4488, 2.0, 1.80518),
        (-16.4397, 3.0, None),  # 20
        (-15.6213, 1.2, 1.84042),
        (-3799.8198, d22, None),  # 22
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
