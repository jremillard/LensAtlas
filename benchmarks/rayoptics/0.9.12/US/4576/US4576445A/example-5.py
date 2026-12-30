"""Zoom lens, 17 elements, 28.8 to 102 mm, f/4.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d15, d29
    1: (0.437, 13.117, 12.227, 38.311196),
    2: (10.972, 7.209, 7.599, 48.848165),
    3: (20.319, 3.704, 1.758, 58.193268),
}


def rows(d5, d12, d15, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (115.6, 1.1, 1.90837),  # 1
        (55.9, 9.8, 1.5186),
        (-334.0, 0.2, None),
        (39.185, 5.9, 1.7481),
        (147.595, d5, None),  # 5
        (134.5, 0.8, 1.90265),
        (16.7, 4.6, None),
        (280.0, 4.3, 1.80518),
        (-22.4, 0.8, 1.77279),
        (43.05, 0.2, None),  # 10
        (24.52, 1.5, 1.80518),
        (37.636, d12, None),
        (-19.04, 1.0, 1.6935),
        (31.0, 5.3, 1.79631),
        (-43.707, d15, None),  # 15
        (89.6, 3.4, 1.62041),
        (-71.4, 0.2, None),
        (71.013, 5.8, 1.56384),
        (-25.131, 0.9, 1.79504),
        (-63.932, 0.2, None),  # 20
        (28.859, 5.2, 1.4645),
        (-272.28, 6.6, None),
        (-182.586, 4.9, 1.87739),
        (27.644, 2.1, None),
        (199.205, 3.6, 1.5186),  # 25
        (-36.907, 0.2, None),
        (36.98, 8.0, 1.51118),
        (-21.004, 0.9, 1.78797),
        (-233.437, d29, None),  # 29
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
