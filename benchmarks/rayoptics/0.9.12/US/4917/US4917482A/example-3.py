"""Zoom lens, 14 elements, 36.01 to 102 mm, f/4.5 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d22, d26
    1: (1.2, 17.149, 5.607, 42.31627),
    2: (4.567, 10.451, 13.228, 42.72644),
    3: (13.231, 4.514, 17.585, 42.99258),
    4: (16.556, 2.5, 12.001, 50.58928),
}


def rows(d5, d11, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (47.187, 1.8, 1.80518),  # 1
        (28.141, 7.188, 1.6516),
        (74.858, 0.1, None),
        (35.298, 5.116, 1.63854),
        (175.359, d5, None),  # 5
        (70.83, 1.2, 1.83481),
        (16.479, 4.0, None),
        (-51.238, 1.1, 1.6968),
        (17.309, 3.338, None),
        (23.866, 2.5, 1.84666),  # 10
        (82.13, d11, None),
        (28.608, 2.627, 1.834),
        (-101.002, 0.1, None),
        (18.783, 2.041, 1.7725),
        (41.339, 0.637, None),  # 15
        (529.593, 1.0, 1.80518),
        (30.495, 2.769, None),
        (-652.591, 1.0, 1.834),
        (12.424, 3.981, 1.48749),
        (-35.133, 0.1, None),  # 20
        (5354.456, 1.8, 1.53172),
        (-33.165, d22, None),
        (-74.974, 1.3, 1.8061),
        (43.605, 0.698, None),
        (41.879, 5.0, 1.5231),  # 25
        (-45.303, d26, None),  # 26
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
