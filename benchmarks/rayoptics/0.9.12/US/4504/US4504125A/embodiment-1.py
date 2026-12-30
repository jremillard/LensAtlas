"""Zoom lens, 13 elements, 67 to 194 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d15, d23
    1: (1.282, 36.535, 11.431, 41.143),
    2: (23.524, 23.47, 2.256, 41.143),
    3: (36.589, 1.228, 11.431, 41.143),
}


def rows(d5, d12, d15, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (104.584, 2.7, 1.78472),  # 1
        (56.047, 7.2, 1.58913),
        (-3513.726, 0.15, None),
        (84.41, 5.0, 1.51633),
        (-2190.332, d5, None),  # 5
        (-186.863, 1.5, 1.713),
        (23.862, 3.7, 1.80518),
        (34.675, 4.0, None),
        (-59.071, 1.45, 1.7725),
        (123.217, 0.64, None),  # 10
        (71.931, 2.95, 1.80518),
        (-7730.28, d12, None),
        (116.711, 5.84, 1.51633),
        (-31.816, 2.2, 1.78472),
        (-54.816, d15, None),  # 15
        (34.489, 4.62, 1.62012),
        (-2770.959, 1.88, None),
        (-229.365, 1.92, 1.76182),
        (191.998, 45.653, None),
        (-18.906, 1.92, 1.7725),  # 20
        (-41.177, 0.15, None),
        (155.437, 4.6, 1.53172),
        (-48.663, d23, None),  # 23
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
