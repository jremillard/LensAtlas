"""Zoom lens, 14 elements, 71.8 to 204 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d14, d24
    1: (2.418, 30.615, 20.115, 40.034694),
    2: (36.218, 14.033, 2.897, 40.033735),
    3: (45.806, 0.668, 6.674, 40.033808),
}


def rows(d5, d11, d14, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (93.5, 1.6, 1.80518),  # 1
        (65.0, 9.5, 1.44679),
        (-239.12, 0.1, None),
        (86.988, 4.5, 1.4645),
        (287.046, d5, None),  # 5
        (-264.85, 0.9, 1.78797),
        (46.8, 6.5, 1.75692),
        (-40.029, 0.9, 1.58913),
        (43.15, 4.8, None),
        (-40.0, 1.0, 1.6516),  # 10
        (-1435.334, d11, None),
        (130.0, 5.5, 1.56384),
        (-28.8, 0.9, 1.80518),
        (-51.115, d14, None),
        (33.6, 5.1, 1.62041),  # 15
        (120.0, 4.0, None),
        (-249.756, 2.0, 1.79504),
        (-6606.577, 36.5, None),
        (118.3, 3.0, 1.51454),
        (-189.871, 4.0, None),  # 20
        (-23.2, 2.3, 1.80411),
        (-61.32, 0.1, None),
        (58.0, 4.0, 1.60342),
        (455.664, d24, None),  # 24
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
