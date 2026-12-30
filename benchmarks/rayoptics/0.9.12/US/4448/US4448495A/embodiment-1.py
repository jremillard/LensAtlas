"""Zoom lens, 13 elements, 50 to 135 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d5, d11, d14, d23
    1: (1e10, 1.762, 32.445, 7.286, 40.454),
    2: (1e10, 37.798, 3.146, 0.55, 40.454),
    3: (424.276, 6.45, 35.681, 9.05, 40.454),
}


def rows(d5, d11, d14, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (120.0, 1.752, 1.80518),  # 1
        (55.327, 8.0, 1.6779),
        (280.5, 0.103, None),
        (70.672, 5.2, 1.67003),
        (475.687, d5, None),  # 5
        (-628.76, 1.29, 1.6968),
        (22.563, 4.566, None),
        (-266.087, 1.191, 1.6583),
        (73.045, 0.496, None),
        (32.767, 2.978, 1.80518),  # 10
        (102.146, d11, None),
        (-45.846, 0.6, 1.67025),
        (104.0, 3.2, 1.6223),
        (-103.464, d14, None),
        (87.999, 4.502, 1.62299),  # 15
        (-54.817, 0.1, None),
        (29.301, 6.503, 1.52),
        (-62.753, 2.001, 1.79504),
        (139.868, 35.507, None),
        (-17.098, 2.0, 1.67003),  # 20
        (-26.311, 0.1, None),
        (-1064.0, 4.0, 1.6228),
        (-53.091, d23, None),  # 23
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
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
