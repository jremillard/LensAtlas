"""Zoom lens, 11 elements, 82.3 to 195 mm, f/4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d14, d20
    1: (4.61, 30.9, 12.77, 57.458935),
    2: (39.0, 1.59, 7.7, 57.33647),
}


def rows(d6, d11, d14, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (72.95, 5.79, 1.51633),  # 1
        (355.189, 0.1, None),
        (80.578, 2.3, 1.80518),
        (49.7, 1.35, None),
        (53.0, 7.19, 1.51633),  # 5
        (1942.416, d6, None),
        (-101.2, 1.7, 1.60311),
        (44.7, 3.58, None),
        (-75.438, 1.5, 1.60311),
        (34.82, 3.8, 1.80518),  # 10
        (140.793, d11, None),
        (81.685, 6.71, 1.48749),
        (-28.98, 1.6, 1.80518),
        (-46.5, d14, None),
        (32.725, 5.64, 1.48749),  # 15
        (65.243, 29.41, None),
        (88.2, 3.19, 1.5231),
        (727.416, 9.24, None),
        (-23.5, 1.9, 1.54072),
        (-38.823, d20, None),  # 20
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
