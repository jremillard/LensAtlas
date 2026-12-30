"""Lens with several focus positions, 9 elements, 121.01 to 121.99 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d14, d16, d18
    1: (16.7, 3.49, 59.0),
    2: (1.13, 6.07, 71.99),
}


def rows(d14, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (65.976, 4.93, 1.72916),  # 1
        (132.426, 0.1, None),
        (48.289, 4.58, 1.5924),
        (72.725, 5.18, None),
        (115.905, 2.0, 1.60342),  # 5
        (41.161, 18.52, None),
        (42.313, 5.02, 1.5924),
        (205.089, 5.53, None),
        (-75.554, 1.5, 1.57501),
        (45.706, 3.43, None),  # 10
        (242.531, 1.5, 1.6668),
        (60.378, 0.3, None),
        (56.943, 8.56, 1.804),
        (-68.338, d14, None),
        (-57.071, 4.44, 1.80518),  # 15
        (-35.823, d16, None),
        (-32.819, 1.7, 1.69895),
        (-74.319, d18, None),  # 18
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
