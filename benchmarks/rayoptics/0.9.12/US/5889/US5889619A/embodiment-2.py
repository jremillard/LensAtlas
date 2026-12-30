"""Zoom lens, 14 elements, 12.88 to 63 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.64  # no value depends on it

POSITIONS = {  # d5, d11, d14, d29
    1: (1.65, 48.38, 2.51, 0.0),
    2: (28.51, 18.87, 5.15, 0.0),
    3: (44.04, 3.65, 4.84, 0.0),
}


def rows(d5, d11, d14, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (113.0, 2.9, 1.834),  # 1
        (51.7, 16.55, 1.48749),
        (-511.003, 0.15, None),
        (49.229, 14.1, 1.497),
        (600.0, d5, None),  # 5
        (129.576, 1.7, 1.816),
        (16.0, 7.51, None),
        (-57.456, 1.5, 1.618),
        (39.113, 0.1, None),
        (27.915, 5.3, 1.80518),  # 10
        (171.423, d11, None),
        (-22.703, 1.5, 1.6968),
        (68.381, 3.55, 1.66998),
        (-120.6, d14, None),
        (0.0, 1.0, None),  # 15
        (71.903, 4.6, 1.84666),
        (-40.836, 6.93, None),
        (-23.707, 1.8, 1.834),
        (35.349, 6.65, 1.618),
        (-35.349, 2.9, None),  # 20
        (40.768, 7.15, 1.497),
        (-40.768, 0.1, None),
        (36.0, 2.0, 1.84666),
        (18.86, 3.86, None),
        (23.205, 6.7, 1.60311),  # 25
        (-254.587, 17.96, None),
        (0.0, 30.0, 1.60342),
        (0.0, 16.2, 1.51633),
        (0.0, d29, None),  # 29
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
